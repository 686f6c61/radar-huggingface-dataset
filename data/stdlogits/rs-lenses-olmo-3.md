# stdlogits/rs-lenses-olmo-3

## Resumen

`stdlogits/rs-lenses-olmo-3` no es un modelo generativo al uso, sino un conjunto de lentes lineales de interpretabilidad (R-lens y S-lens) ajustadas para la familia completa de OLMo 3 7B de AI2: el modelo base `Olmo-3-1025-7B` y los checkpoints de sus dos lineas de post-entrenamiento, Instruct y Think (SFT, DPO y modelo final de cada una), siete checkpoints en total.

Las lentes son matrices lineales de `[d, d]` (d = 4.096) por capa que proyectan representaciones internas del modelo a un ranking sobre el vocabulario de tokens. La R-lens lee lo que un vector del flujo residual en la capa `L` hace decir al modelo tras actuar las capas posteriores (se combina con la norm final y el unembedding `W_U`); la S-lens lee que entradas producen un vector en la capa `L` (se combina con los embeddings `W_E`). Se ajustan con un unico estimador sobre los mismos 1.000 documentos web.

Su relevancia actual es metodologica: permiten inspeccionar cada neurona MLP y cada cabeza de atencion de OLMo 3 de forma comparable a lo largo de la escalera de post-entrenamiento (base → SFT → DPO → modelo final), y los resultados se publican como dataset (`stdlogits/neuron-lens-olmo-3`) y codigo en GitHub. El repo ocupa 60,1 GB por contener las lentes de los siete checkpoints.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lentes lineales (R-lens / S-lens) sobre un transformer post-norm de 32 capas y anchura 4.096 (modelos base OLMo 3 7B) |
| Parametros totales | No disponible para las lentes; modelo base de ~7B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (matrices en fp32) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | ficheros `.pt` (dicts de matrices fp32 por capa; 67 MB por capa, 2,1 GB por fichero en el modelo base) |

## Arquitectura y entrenamiento

Las lentes se ajustan con un unico estimador sobre la misma muestra de 1.000 documentos web para los siete checkpoints. La R-lens aprende `J[L]`, que mapea la salida de la capa `L` al flujo residual que entra en el ultimo bloque (penultima capa), siendo `J[n-2]` y `J[n-1]` identidad; tambien existe la variante `mid.pt` que mapea la entrada del MLP de la capa `L` al penultimo bloque. La S-lens aprende `K[L]`, que mapea embeddings de tokens a la entrada del MLP (`mid.pt`) o a la salida de la capa (`out.pt`). Ademas se almacena `scale.pt` con la desviacion (escala) por coordenada en la entrada de cada norm (`in[L]`, `mid[L]`).

OLMo 3 es post-norm: solo normaliza las salidas de sus subcapas, `h + norm(attn(h))`, por lo que las cabezas y MLP leen el residual directamente; sin peso de norm de entrada, una fila de lectura se convierte en un vector en la metrica del residual con `γ = 1`. El layout de `lens.pt` sigue el de `camilablank/workspace-lenses` (`J`, `n_prompts`, `source_layers`, `d_model`, `provenance`), y `provenance` registra el corpus, las reglas y la diferencia split-half por capa. La fiabilidad split-half por capa se situa entre 0,00 y 0,09 segun checkpoint y tipo de lente. La regla de lectura es: `out` lee salidas de MLP y entradas de atencion; `mid` lee entradas de MLP y salidas de atencion.

## Capacidades

- Lectura del flujo residual de OLMo 3 a traves de la R-lens: dado un vector de capa `L`, obtener el ranking de tokens que el modelo produciria tras las capas posteriores.
- Lectura inversa mediante la S-lens: dado un vector de capa `L`, identificar que tokens de entrada lo producen.
- Inspeccion por capa de cada neurona MLP y cada cabeza de atencion en los siete checkpoints (base, Instruct SFT/DPO/final, Think SFT/DPO/final).
- Trazado del efecto del post-entrenamiento (SFT, DPO) sobre las representaciones internas comparando lentes del mismo tipo entre checkpoints.
- Extraccion de rankings sobre el vocabulario (`W_U`) y sobre entradas (`W_E`).
- No es un modelo generativo: no tiene capacidades de chat, tool calling, agentes ni multilingues.

## Casos de uso

- Auditoria de neuronas MLP: usando `r-lens/lens.pt` y `s-lens/out.pt` sobre la salida de capa `L`, obtener que tokens promueve cada neurona y que entradas la activan, para catalogar neuronas interpretables (regla `out`).
- Inspeccion de cabezas de atencion: aplicar `r-lens/mid.pt` a la salida de atencion para ver el ranking de tokens que produce, y `s-lens/mid.pt` para saber que tokens la alimentan (`mid`).
- Seguimiento del post-entrenamiento: comparar los rankings de una misma neurona entre `Olmo-3-1025-7B`, `Olmo-3-7B-Instruct` y `Olmo-3-7B-Think` para detectar cambios inducidos por SFT y DPO.
- Investigacion de razonamiento: usar la lente del checkpoint `Think` para estudiar que tokens se promueven en las capas intermedias durante cadenas de razonamiento.
- Analisis de robustez y sesgos: inspeccionar con las lentes que tokens se asocian a representaciones de las ultimas capas en distintos documentos web.
- Reproduccion de resultados: el repo incluye `provenance` con corpus, reglas y diferencia split-half, lo que permite reproducir las metricas de fiabilidad por capa (0,00-0,09) mediante el codigo de GitHub.
- Dataset de neuronas: las lentes permiten regenerar `stdlogits/neuron-lens-olmo-3`, usado para estudios comparativos de interpretabilidad entre familias (Qwen3, Gemma 4, Pythia, etc.).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de tareas en la informacion disponible. Los unicos datos de calidad de las lentes son las diferencias split-half por capa, en un rango de 0,00 a 0,09 para R-lens y S-lens en todos los checkpoints.

## Requisitos de hardware

- Almacenamiento: repo de 60,1 GB (siete checkpoints); cada fichero de lente ocupa 2,1 GB y cada capa 67 MB, en fp32.
- Memoria para ajustar/leer lentes del modelo base de 7B: se requiere ademas cargar el modelo OLMo 3 7B; no se indica VRAM especifica en la informacion disponible.
- Cabe en GPU consumer para inferencia del modelo base en cuantizacion, pero no hay datos publicados de cuantizacion de las lentes (solo fp32).
- Opciones de despliegue: no disponible; el codigo y metodo estan en GitHub (`stdlogits/neuron-lens`).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo/coleccion | Base | Num. checkpoints | File | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| `stdlogits/rs-lenses-olmo-3` | OLMo 3 7B (base + Instruct + Think) | 7 | R-lens (lens.pt, mid.pt) y S-lens (mid.pt, out.pt) + scale.pt | MIT | HF + GitHub |
| `stdlogits/rs-lenses-qwen3` | Qwen3 | No disponible | R/S | No disponible | HF |
| `stdlogits/rs-lenses-gemma-4` | Gemma 4 12B | No disponible | R/S | No disponible | HF |
| `stdlogits/rs-lenses-pythia` | Pythia | No disponible | R/S | No disponible | HF |

## Limitaciones y advertencias

- No es un modelo de lenguaje: las lentes no generan texto, no hacen tool calling ni soportan agentes. Solo interpretan representaciones internas de OLMo 3.
- Las lentes se ajustan sobre 1.000 documentos web; su validez fuera de esa distribucion de dominio no esta garantizada.
- La fiabilidad split-half varia de 0,00 a 0,09 por capa; lecturas con valores cercanos a 0 implican mayor incertidumbre.
- Las matrices estan en fp32 y no hay versiones cuantizadas publicadas; el repo es de gran tamano (60,1 GB).
- La lectura R-lens depende de la norm final y del unembedding `W_U` del checkpoint correspondiente: usar la lente de un checkpoint con otro modelo produce resultados invalidos.
- La licencia MIT aplica a las lentes; las licencias de los modelos base OLMo 3 de AI2 deben verificarse por separado antes de uso comercial.
- Idiomas soportados por las lentes no disponibles; el corpus son documentos web sin detalle de composicion linguistica publicado.
- No hay benchmarks de tareas publicados que permitan comparar su rendimiento frente a otras tecnicas de interpretabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/rs-lenses-olmo-3
- Dataset de neuronas: https://huggingface.co/datasets/stdlogits/neuron-lens-olmo-3
- Codigo y metodo: https://github.com/stdlogits/neuron-lens
- Modelo base: https://huggingface.co/allenai/Olmo-3-1025-7B
- Checkpoints Instruct: https://huggingface.co/allenai/Olmo-3-7B-Instruct-SFT, https://huggingface.co/allenai/Olmo-3-7B-Instruct-DPO, https://huggingface.co/allenai/Olmo-3-7B-Instruct
- Checkpoints Think: https://huggingface.co/allenai/Olmo-3-7B-Think-SFT, https://huggingface.co/allenai/Olmo-3-7B-Think-DPO, https://huggingface.co/allenai/Olmo-3-7B-Think
- Otras familias: https://huggingface.co/stdlogits/rs-lenses-qwen3, https://huggingface.co/stdlogits/rs-lenses-qwen3.5, https://huggingface.co/stdlogits/rs-lenses-gemma-4, https://huggingface.co/stdlogits/rs-lenses-olmo-hybrid, https://huggingface.co/stdlogits/rs-lenses-olmicro, https://huggingface.co/stdlogits/rs-lenses-pythia
- Layout de referencia: https://huggingface.co/camilablank/workspace-lenses
- Paper referenciado en tags: arxiv:2508.21258
