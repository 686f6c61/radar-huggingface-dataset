# WUrbane/vartrace-optimizer-arms-130m

## Resumen

vartrace-optimizer-arms-130m es una colección de 44 modelos de lenguaje de 130 millones de parámetros publicada por el usuario WUrbane en Hugging Face. Cada subcarpeta del repositorio es un modelo completo y autónomo, obtenido por ajuste fino (fine-tuning) a partir de un modelo base preentrenado con AdamW o con Muon (`OptimizerStudy/adamw_*` y `OptimizerStudy/muon_*`). El propósito declarado en la model card es estudiar qué matrices ocultas actualiza el optimizador Muon (los denominados "component arms") y la forma espectral de la actualización ("spectral arms").

El repositorio no es un modelo de propósito general, sino un banco de experimentos de investigación sobre optimizadores: cada variante difiere en el subconjunto de matrices que Muon actualiza (atención, FFN, proyecciones q/k/v/o, capas pares, etc.) o en el parámetro espectral p (0.0, 0.5, 1.0), manteniendo constantes el resto de hiperparámetros (682 pasos, rotación k0, semilla 20261021, precisión fp32, hardware h200). El interés actual radica en la creciente atención de la comunidad por optimizadores alternativos a AdamW, como Muon, para el entrenamiento de transformers.

La información pública disponible es muy limitada: no se especifican licencia, idiomas, pipeline ni resultados de benchmarks, y el repositorio ocupa 44,6 GB, lo que refleja el almacenamiento de las 44 variantes en precisión fp32.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer causal para modelado de lenguaje (deducida del pipeline `AutoModelForCausalLM`; detalles de capas no disponibles) |
| Parámetros totales | 130 millones (según el nombre del repositorio) |
| Parámetros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (los pesos se publican en fp32) |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (librería transformers) |

## Arquitectura y entrenamiento

La arquitectura concreta no se detalla en la model card, más allá de que se trata de un modelo de lenguaje causal compatible con `AutoModelForCausalLM` de transformers y de 130 millones de parámetros. Cada subcarpeta contiene un directorio de modelo completo con su propia model card y un fichero `EXPORT.json` con hiperparámetros, hashes y modelo base.

El entrenamiento consiste en un ajuste fino de 682 pasos sobre modelos base preentrenados con AdamW o Muon. Las variantes se organizan en dos familias (`pretrain-adamw_*` y `pretrain-muon_*`) y en "arms" que determinan qué matrices actualiza Muon: `all`, `attn`, `attn_down`, `down`, `even_layers`, `ffn`, `ffn_every3`, `gate`, `gate_up`, `k`, `none`, `o`, `q`, `qk`, `up`, `v`, `vo`, `vo_ffn`, además de las variantes espectrales `spectral_p0`, `spectral_p05` y `spectral_p1` (con p = 0.0, 0.5 y 1.0 respectivamente). El learning rate principal es 0.001 para las variantes AdamW (salvo `arm-none`, con 0.0001) y 0.0003 para las variantes Muon (salvo `arm-none`, con 3e-05, y las espectrales p05/p1, con 0.0001). Todas las ejecuciones usan rotación k0, semilla 20261021, precisión fp32 y hardware h200.

## Capacidades

- Generación de texto autoregresiva mediante `AutoModelForCausalLM` y `AutoTokenizer` de transformers.
- Capacidad de ajuste fino y evaluación comparativa de optimizadores (AdamW frente a Muon) sobre subconjuntos de matrices.
- Estudio de la forma espectral de las actualizaciones del optimizador mediante las variantes `spectral_p0`, `spectral_p05` y `spectral_p1`.
- Soporte de tool calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible.
- Capacidades especiales (modo thinking, visión, audio): no disponible.

## Casos de uso

- Investigación sobre optimizadores: comparar el efecto de actualizar con Muon distintas matrices (atención, FFN, proyecciones q/k/v/o) manteniendo el resto de condiciones constantes, gracias a las 44 variantes con idénticos pasos, semilla y precisión.
- Reproducción de experimentos: cada subcarpeta incluye un `EXPORT.json` con hiperparámetros y hashes, lo que permite reproducir exactamente cada ejecución de ajuste fino.
- Estudio de la forma espectral: las variantes `spectral_p0`, `spectral_p05` y `spectral_p1` permiten analizar cómo el parámetro espectral p afecta a la dinámica de entrenamiento.
- Benchmarking de optimizadores en modelos pequeños: con 130 millones de parámetros, el modelo sirve como banco de pruebas de bajo coste para comparar AdamW y Muon antes de escalar a modelos mayores.
- Docencia y formación: ilustrar de forma práctica qué es un "component arm" y cómo se diseña un experimento controlado de optimización en transformers.
- Integración en pipelines de evaluación: al ser compatible con transformers, puede cargarse con `from_pretrained(repo, subfolder=sub)` en scripts de evaluación automática de pérdida o perplejidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: alrededor de 0,5 GB en fp32 para un modelo de 130 millones de parámetros (130 M × 4 bytes), más el overhead de activaciones y del tokenizador; no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible; el entrenamiento se realizó en hardware h200 según la model card.
- Cabe en GPU de consumo: sí, por tamaño (un modelo de 130 M en fp32 ocupa aproximadamente 0,5 GB), aunque no se especifican GPU concretas.
- Opciones de despliegue: transformers (carga por subcarpeta con `AutoModelForCausalLM.from_pretrained`); no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.
- Nota de almacenamiento: el repositorio completo ocupa 44,6 GB, por lo que conviene descargar solo la subcarpeta de interés.

## Comparativa con modelos similares

No se dispone de información suficiente para comparar este repositorio con alternativas concretas: no se publican benchmarks, licencia ni detalles de arquitectura más allá del tamaño de 130 millones de parámetros. Como referencia de categoría, existen modelos de ~130 M parámetros de propósito general (por ejemplo, la familia GPT-2 small o modelos tipo Pythia-160M), pero no se han encontrado datos en la información proporcionada que permitan una comparación rigurosa.

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vartrace-optimizer-arms-130m | 130 M | no disponible | no disponible | Hugging Face (44 subcarpetas) |
| Alternativas de ~130 M | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- No se especifica licencia, por lo que el uso comercial queda sin autorización explícita y debe consultarse con el autor.
- No se indican idiomas soportados ni datos de entrenamiento; el rendimiento lingüístico real es desconocido.
- No hay benchmarks publicados, por lo que no puede evaluarse su calidad frente a otros modelos.
- El modelo está concebido como artefacto de investigación sobre optimizadores, no como modelo listo para producción.
- Riesgo de alucinación y sesgos: no evaluados ni documentados.
- Longitud de contexto desconocida, lo que impide planificar aplicaciones con ventanas largas.
- El repositorio ocupa 44,6 GB y contiene 44 variantes; descargar el conjunto completo es costoso en almacenamiento.
- Los pesos se publican en fp32, lo que multiplica el tamaño frente a formatos de menor precisión; no se ofrecen cuantizaciones GGUF ni similares.
- La información de la model card es experimental y no incluye métricas de convergencia ni curvas de pérdida.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/WUrbane/vartrace-optimizer-arms-130m
- Modelos base referenciados en la model card (no verificados): `OptimizerStudy/adamw_*` y `OptimizerStudy/muon_*` en Hugging Face.
- No se han encontrado otros enlaces (papers, blogs, repositorios o demos) en la información disponible.
