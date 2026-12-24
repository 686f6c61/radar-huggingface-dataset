# tensorkelechi/qwen3-vl-megastyle-sae-L18

## Resumen

Qwen3-VL MegaStyle SAE (Layer 18) es un autoencoder disperso (SAE) de tipo top-k entrenado sobre activaciones de imagen de la capa 18 de Qwen3-VL congelado, tal y como lo carga Qwen-Image 2.1. No es un modelo generativo, sino una herramienta de interpretabilidad: descompone las activaciones del encoder visual de Qwen3-VL en 16.384 caracteristicas dispersas con las que analizar que representa internamente el modelo, en este caso con enfasis en el concepto de estilo.

El checkpoint lo publica el usuario tensorkelechi y forma parte de un estudio mas amplio sobre separacion de estilo y contenido en Qwen3-VL. Se entreno con 48.000 imagenes MegaStyle que cubren 6.000 estilos (8 sujetos por estilo), con una arquitectura de diccionario de dimension 4096, 16.384 caracteristicas y k = 32 activas por token. Su relevancia radica en que permite auditar representaciones de un VLM grande sin reentrenarlo: 53 de las 889 caracteristicas frecuentes muestran un η² de estilo superior a 0,5 y 136 superan 0,3, frente a un valor de azar de 0,125.

Es un artefacto experimental y especifico de una capa: solo es valido sobre activaciones de la capa 18 del Qwen3-VL exacto con el que se entreno. Para analisis de estilo mas limpio, el autor recomienda su SAE de la capa 36.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Autoencoder disperso top-k (SAE) sobre activaciones de Qwen3-VL, capa 18 |
| Parametros totales | No disponible (diccionario de dimension 4096 y 16.384 caracteristicas; `sae.pt` ocupa 0,5 GB en el repo) |
| Parametros activos | k = 32 caracteristicas activas por token (dispersidad top-k) |
| Longitud de contexto | No disponible (no es un modelo de lenguaje; depende del contexto de Qwen3-VL) |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible (modelo de representaciones visuales, no multilingue en sentido estricto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`sae.pt`), mas `summary.json` y `features.jsonl` |

## Arquitectura y entrenamiento

El componente es un SAE top-k con diccionario de 4096 dimensiones de entrada, 16.384 caracteristicas latentes y k = 32 activas por token. Se entrena sobre activaciones de imagen brutas de la capa 18 del Qwen3-VL congelado que utiliza Qwen-Image 2.1 como encoder. El dataset de entrenamiento son 48.000 imagenes MegaStyle repartidas en 6.000 estilos con 8 sujetos por estilo, lo que permite medir la selectividad de cada caracteristica respecto al estilo frente al contenido.

En evaluacion held-out, la reconstruccion alcanza un FVU de 0,010 con 1.543 caracteristicas vivas de 16.384. El autor advierte que la varianza de la capa 18 esta dominada por unos pocos canales de activacion masivos, por lo que ese FVU no es comparable con el de la capa 36 (FVU de 0,280). En selectividad de estilo, 53 de 889 caracteristicas frecuentes superan η² = 0,5 y 136 superan 0,3, frente a un valor de azar de 0,125 y una mediana de 0,127. Como nota tecnica importante, la DiT de Qwen-Image sobrescribe las filas de tokens de imagen con latentes VAE, de modo que estas caracteristicas describen lo que ve el encoder y no lo que la DiT lee directamente.

## Capacidades

- Extraccion de caracteristicas interpretables de activaciones visuales de Qwen3-VL (capa 18) mediante codificacion en un diccionario disperso de 16.384 caracteristicas.
- Analisis y cuantificacion de conceptos de estilo: cada caracteristica puede etiquetarse y puntuarse segun frecuencia y η² de estilo.
- Reconstruccion aproximada de la activacion original a partir de k = 32 caracteristicas activas.
- Auditoria de representaciones de modelos visuales: deteccion de caracteristicas frecuentes, muertas o dominadas por canales masivos.
- Analisis de relacion estilo-contenido sobre imagenes y sujetos, gracias al diseno 8 sujetos por estilo del dataset.
- No es un modelo generativo: no produce texto, imagenes ni codigo.
- No dispone de tool calling, capacidades de agente, razonamiento multi-paso ni modo thinking.

## Casos de uso

- Investigacion de interpretabilidad mecanica en VLMs: cargar `sae.pt` y codificar activaciones de la capa 18 de Qwen3-VL para obtener vectores dispersos de 16.384 caracteristicas sobre los que estudiar selectividad de conceptos.
- Clasificacion y analisis de estilo visual: usar el `features.jsonl` con frecuencia y η² de estilo por caracteristica para identificar que caracteristicas actuan como indicadores de estilo frente a sujeto.
- Auditoria de calidad de representaciones: detectar caracteristicas muertas (solo 1.543 de 16.384 estan vivas en held-out) y comparar la utilidad de la capa 18 frente a la capa 36 antes de disenar pipelines de edicion o control.
- Estudio comparativo de capas en Qwen3-VL: emplear este SAE junto al de la capa 36 para medir como evoluciona la separacion estilo-contenido a lo largo de la red.
- Generacion de datasets etiquetados de estilos: combinar las etiquetas de caracteristicas y las imagenes top almacenadas en `features.jsonl` para construir recursos supervisados de estilo a partir de activaciones.
- Monitorizacion de despliegues de edicion de imagen con Qwen-Image: como herramienta de diagnostico offline de lo que codifica el encoder visual, para explicar por que ciertos prompts de estilo producen o no cambios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks de proposito general en la informacion disponible. Las metricas propias del SAE son las siguientes:

| Metrica | Valor |
|---|---|
| Caracteristicas con η² de estilo > 0,5 (de 889 frecuentes) | 53 |
| Caracteristicas con η² de estilo > 0,3 | 136 |
| η² de azar | 0,125 |
| Mediana de η² | 0,127 |
| FVU en held-out | 0,010 |
| Caracteristicas vivas | 1.543 de 16.384 |
| Dimension del diccionario / caracteristicas / k | 4096 / 16.384 / 32 |
| Imagenes de entrenamiento | 48.000 en 6.000 estilos (8 sujetos por estilo) |

## Requisitos de hardware

- Inferencia del SAE: tensor de entrada por lote de forma (batch, 4096) y diccionario de 4096 x 16.384; el checkpoint ocupa 0,5 GB, por lo que cabe con holgura en cualquier GPU de consumo (RTX 4090, RTX 3090, incluso GPUs de 8 GB) y puede ejecutarse en CPU para lotes pequenos.
- Para generar las activaciones de entrada se necesita ejecutar Qwen3-VL congelado: los requisitos de VRAM dependen del tamano del checkpoint de Qwen3-VL empleado, dato no disponible en la informacion proporcionada.
- Despliegue del SAE: carga directa con PyTorch (`torch.load` con `map_location="cpu"`) y la clase `SAE` del autor; no aplican servidores de inferencia como vLLM, TGI, llama.cpp u Ollama, porque no es un modelo de lenguaje ni esta en formato GGUF.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Capa | Caracteristicas | η² > 0,3 | η² > 0,5 | FVU | Licencia |
|---|---|---|---|---|---|---|
| Qwen3-VL MegaStyle SAE L18 (este) | 18 | 16.384 (k = 32) | 136 | 53 | 0,010 | MIT |
| qwen3-vl-megastyle-sae-L36 | 36 | no disponible | 386 | 165 | 0,280 | no disponible |

Otros SAE publicos de Qwen3-VL: no disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Especificidad de capa: el checkpoint solo es valido sobre activaciones de la capa 18 del Qwen3-VL exacto con el que se entreno; con otra capa o version del modelo los resultados carecen de sentido.
- El FVU de 0,010 esta dominado por unos pocos canales de activacion masivos y no es comparable con el de la capa 36 (0,280); no debe usarse como medida unica de calidad.
- La capa 18 separa el estilo mucho peor que la capa 36 (136 frente a 386 caracteristicas con η² > 0,3): para analisis de estilo, la capa 36 es la opcion preferible.
- Las caracteristicas describen lo que ve el encoder visual, no lo que la DiT de Qwen-Image lee directamente, porque las filas de tokens de imagen se sobrescriben con latentes VAE.
- Dispersidad de uso: solo 1.543 de 16.384 caracteristicas estan vivas en held-out; la mayoria no aporta informacion util.
- No es un modelo generativo ni un asistente: no debe evaluarse con benchmarks de tareas como MMLU o HumanEval.
- Sesgos: el entrenamiento se limita a imagenes MegaStyle, por lo que la selectividad de estilo esta sesgada hacia ese dominio y no se ha medido la transferencia a otras distribuciones.
- Licencia MIT: permite uso comercial y modificacion, pero la utilidad practica del artefacto esta restringida a investigacion en interpretabilidad.
- El repositorio no tiene descargas ni likes y fue creado el 24 de diciembre de 2026; no existe validacion independiente de sus resultados.

## Enlaces

- Hugging Face: https://huggingface.co/tensorkelechi/qwen3-vl-megastyle-sae-L18
- SAE de la capa 36: https://huggingface.co/tensorkelechi/qwen3-vl-megastyle-sae-L36
- Articulo del estudio: https://artifacts.kelechi.cc/articles/qwen3-vl-style-sae
- Style Atlas: https://artifacts.kelechi.cc/style_atlas/
- Codigo: https://github.com/kelechi-c/style-sae
