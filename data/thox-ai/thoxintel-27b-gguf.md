# Thox-ai/ThoxIntel-27B-GGUF

## Resumen

ThoxIntel-27B-GGUF es un paquete de cuantizaciones GGUF publicado por Thox-ai sobre el modelo base DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF, un derivado multimodal de la familia Qwen 3.6 de 27B con capacidad image-text-to-text. Thox-ai no ha entrenado el modelo ni modificado los pesos: su aportacion se limita al empaquetado de inferencia (builds Q4_K_M y Q8_0, familias regulares y MTP, mas un proyector de vision mmproj-F16).

El repositorio ocupa 97,5 GB y contiene multiples variantes de cuantizacion, con 26.895.998.464 parametros declarados en los metadatos del Hub. Su relevancia actual radica en que permite ejecutar un modelo multimodal de ~27B en entornos locales con llama.cpp y Ollama, incluyendo builds con multi-token prediction (MTP) para acelerar la decodificacion. La model card advierte explicitamente de que se trata de un build "uncensored" con provenance no documentado, orientado a evaluacion e investigacion y no a despliegue directo ante usuarios finales sin salvaguardas propias.

El modelo soporta unicamente ingles, usa plantilla de chat tipo ChatML (`im_start`/`im_end`) y se distribuye bajo licencia Apache-2.0 declarada, si bien los pesos son una redistribucion de terceros cuya licencia conviene verificar antes de cualquier redistribucion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text) con soporte MTP; detalles internos no disponibles |
| Parametros totales | 26.895.998.464 (~27B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M y Q8_0, cada una en familia regular y MTP; proyector de vision mmproj-F16 |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (declarada; pesos de terceros) |
| Formato de pesos | GGUF (libreria gguf) |

## Arquitectura y entrenamiento

El modelo base es un derivado de Qwen 3.6 de 27B en formato GGUF, empaquetado con capacidades multimodales image-text-to-text y multi-token prediction (MTP). Las cuantizaciones se generaron con imatrix, segun las etiquetas del repositorio. No se dispone de informacion detallada sobre el numero de capas, atencion, ventana de contexto ni composicion del dataset de entrenamiento del modelo fuente.

Thox-ai declara que no ha entrenado el modelo ni realizado cambios en los pesos: el trabajo consiste en generar y publicar los builds GGUF y el proyector multimodal. La model card senala que la mezcla de entrenamiento upstream no esta documentada, lo que constituye un riesgo de provenance, y no se reportan detalles sobre RLHF, DPO ni otras fases de alineamiento. Si se publica una evaluacion interna limitada a ARC-Challenge (ver seccion de benchmarks).

## Capacidades

- Generacion de texto conversacional en ingles con plantilla ChatML.
- Entrada multimodal de imagen y texto (pipeline image-text-to-text) mediante el proyector mmproj-F16.
- Multi-token prediction (MTP) en las variantes correspondientes para acelerar la decodificacion.
- Conversacion multi-turno (tag "conversational").
- Compatible con endpoints (tag "endpoints_compatible").
- Comportamiento de rechazo reducido por diseno del build fuente (uncensored).
- No se documentan capacidades especificas de tool calling, function calling, agentes o modo de razonamiento extendido.

## Casos de uso

- Evaluacion de modelos multimodales en local: cargar el GGUF Q4_K_M junto con mmproj-F16 en llama.cpp para estudiar comportamiento image-text-to-text sin depender de APIs externas, aprovechando que el paquete es publico y autocontenido.
- Investigacion sobre alineamiento y rechazo: el build "uncensored" permite estudiar diferencias de comportamiento frente a modelos alineados, siempre en entornos controlados de laboratorio.
- Prototipado de asistentes conversacionales en ingles: la ventana de chat ChatML y el soporte multi-turno facilitan experimentos de dialogo, aunque la model card desaconseja exponerlo a usuarios finales sin salvaguardas.
- Experimentos de aceleracion con MTP: comparar latencia y throughput entre las variantes MTP y las regulares en el mismo hardware para medir el beneficio de multi-token prediction.
- Despliegue en Ollama para pruebas internas: el Q4_K_M es byte-identico al publicado como `Thox-ai/thoxintel:27b`, lo que permite reproducir exactamente el comportamiento del paquete desde Ollama.
- Analisis de imagenes en pipelines de investigacion: uso del proyector mmproj-F16 para tareas de descripcion o pregunta-respuesta sobre imagenes en entornos aislados, con revision humana de resultados.
- Benchmarking comparativo de cuantizaciones: evaluar la degradacion de precision entre Q4_K_M y Q8_0 (por ejemplo en ARC-Challenge) para decidir el compromiso tamano/calidad en despliegues locales.

## Benchmarks y rendimiento

| Benchmark | Q8_0 | Q4_K_M |
|---|---|---|
| ARC-Challenge | 0.6169 | 0.6143 |

No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks en la informacion disponible. La model card indica que no se publica ningun resultado THOX GATE49 para este paquete y que las afirmaciones de benchmarks upstream sobre otros builds del modelo fuente no son aplicables.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita; con ~27B de parametros, Q4_K_M requiere aproximadamente 14-16 GB de VRAM/peso cuantizado y Q8_0 en torno a 27-30 GB, mas el proyector mmproj-F16 y el overhead de contexto.
- GPU recomendadas: no disponibles en la documentacion. Por tamano, Q4_K_M puede ejecutarse en GPUs consumer de 16-24 GB (por ejemplo, RTX 4090 o RTX 3090) y Q8_0 en GPUs profesionales tipo A100/H100 o en configuraciones con offload a CPU.
- Cabe en GPU consumer: previsiblemente si con Q4_K_M en GPUs de 24 GB; Q8_0 no cabe en una unica GPU consumer de 24 GB.
- Opciones de despliegue: llama.cpp (`llama-cli` con `--mmproj` para imagenes) y Ollama (`ollama run Thox-ai/thoxintel:27b` para el Q4_K_M). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponibles; el paquete incluye variantes MTP orientadas a reducir latencia de decodificacion, pero no se publican cifras.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de benchmarks ni especificaciones de modelos comparables en la misma categoria.

## Limitaciones y advertencias

- Comportamiento de rechazo reducido por diseno del build fuente ("uncensored"); no apto para uso directo con usuarios finales sin salvaguardas propias.
- Riesgo de provenance: la mezcla de entrenamiento del modelo fuente no esta documentada.
- La cuantizacion degrada la precision respecto a los pesos originales (se observa una diferencia minima en ARC-Challenge, pero no se descartan efectos mayores en otras tareas).
- Ventana de contexto no documentada: no se puede planificar su uso en tareas de contexto largo.
- Solo ingles: no hay soporte multilingue declarado.
- Licencia Apache-2.0 declarada, pero los pesos son una redistribucion de terceros; verificar la licencia antes de cualquier redistribucion.
- Uso previsto limitado a evaluacion e investigacion; fuera de alcance el despliegue end-user sin revision, asi como decisiones medicas, legales, financieras o de seguridad critica sin supervision humana.
- Riesgo de alucinacion inherente a modelos de este tipo; no se documentan evaluaciones de veracidad.
- Repositorio de 97,5 GB: el almacenamiento necesario para descargar todas las variantes es elevado.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxIntel-27B-GGUF
- Modelo base: https://huggingface.co/DavidAU/Qwen3.6-27B-Fable-Fusion-711-Uncensored-Heretic-NM-DAU-NEO-MAX-MTP-GGUF
- Ollama: https://ollama.com/Thox-ai/thoxintel
- Assets del repo: https://huggingface.co/Thox-ai/ThoxIntel-27B-GGUF/resolve/main/assets/thox-stack.svg
