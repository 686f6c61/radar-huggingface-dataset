# reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF

## Resumen

DistilQwen3-1.7B-uncensored-GGUF es la variante cuantizada en formato GGUF del modelo DistilQwen3-1.7B-uncensored, desarrollado por Convergent Intelligence LLC (Research Division) bajo el identificador de Hugging Face `reaperdoesntknow`. Se trata de un modelo destilado a partir de Qwen3-30B-A3B mediante un proceso de destilacion de conocimiento con pesos ponderados por discrepancia, que comprime las capacidades de un modelo de mezcla de expertos de 30.000 millones de parametros totales en un transformer denso de aproximadamente 2.030 millones de parametros.

El modelo se presenta como una version "uncensored", es decir, con los filtros de rechazo y alineamiento de seguridad reducidos o eliminados, orientada a usos donde el modelo base rechazaria peticiones por politicas de contenido. La variante GGUF esta pensada para despliegue en entornos de borde (edge) y en hardware de consumo, con compatibilidad con runtimes de inferencia locales como llama.cpp u Ollama, segun indican las etiquetas `edge` y `endpoints_compatible`.

Es relevante en el ecosistema actual porque demuestra la viabilidad de destilar modelos MoE grandes hacia arquitecturas densas pequenas manteniendo parte del comportamiento del profesor, y porque ofrece una alternativa de licencia Apache 2.0 para experimentacion sin restricciones de uso comercial. El repositorio acumula 3.950 descargas y un tamano de 9,0 GB, coherente con multiples niveles de cuantizacion GGUF del modelo de 2.030 millones de parametros.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (destilado de un modelo MoE, Qwen3-30B-A3B) |
| Parametros totales | 2.031.739.904 (aprox. 2,03 B) |
| Parametros activos | No aplica (modelo denso; el profesor era MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF (multiples niveles; niveles concretos no disponibles) |
| Idiomas soportados | no disponibles |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (repo de 9,0 GB); safetensors en el modelo base |

## Arquitectura y entrenamiento

El modelo es un transformer denso de aproximadamente 2.030 millones de parametros, obtenido por destilacion de conocimiento desde Qwen3-30B-A3B, un modelo de mezcla de expertos con 30.000 millones de parametros totales y 3.000 millones activos. La model card menciona una metodologia propia denominada "Discrepancy Calculus" y "Topological Knowledge Distillation", con un operador de discrepancia Df(x) y una descomposicion BV (variacion acotada) que informan el pipeline de entrenamiento. Segun el autor, las fronteras estructurales detectadas durante el entrenamiento quedan "horneadas" en los pesos y se preservan tras la cuantizacion, al no depender de la precision numerica.

El proceso de destilacion se realizo con pesos ponderados por discrepancia (proof-weighted distillation) sobre GPUs H100, segun la informacion del portfolio del autor. El modelo forma parte de una serie con tres variantes de profesor (Instruct, Thinking y Coder). No se dispone de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron fases de RLHF o DPO. La variante "uncensored" sugiere un ajuste fino adicional para reducir el rechazo de peticiones, aunque el autor no documenta el procedimiento exacto en la informacion disponible.

## Capacidades

- Generacion de texto conversacional multi-turno, segun la etiqueta `conversational`.
- Razonamiento y generacion de codigo heredados del profesor Qwen3-30B-A3B, aunque con perdida esperable por la compresion a 2 B de parametros.
- Destilacion orientada a eficiencia en dispositivos de borde (etiquetas `edge` y `distillation`).
- Comportamiento "uncensored": menor tasa de rechazo ante peticiones que el modelo base filtraria.
- Compatibilidad con endpoints de inferencia (etiqueta `endpoints_compatible`), lo que sugiere integracion con APIs tipo OpenAI.
- Soporte de tool calling / function calling: no disponible en la informacion.
- Capacidades multimodales (vision, audio): no disponibles.
- Modo thinking con etiquetas think: no confirmado en la informacion disponible.
- Idiomas soportados: no disponibles.

## Casos de uso

- Despliegue local en hardware de consumo: al ser un modelo de 2 B en GGUF, puede ejecutarse en portatiles y equipos sin GPU dedicada mediante llama.cpp u Ollama, con cuantizaciones de 4 bits que reducen el peso a aproximadamente 1,2-1,5 GB.
- Experimentacion en investigacion sobre destilacion: sirve como caso de estudio de compresion MoE a denso con licencia Apache 2.0, permitiendo reproducir o comparar metodologias de destilacion sin restricciones legales.
- Generacion de texto creativo sin filtros: el caracter "uncensored" lo hace adecuado para escritura de ficcion, guiones o narrativa donde el modelo base rechazaria ciertos temas.
- Prototipado rapido de asistentes conversacionales: su tamano reducido permite iterar en local con latencia baja antes de escalar a modelos mayores.
- Educacion e investigacion sobre sesgos y seguridad: util para estudiar como se comporta un modelo sin alineamiento de seguridad, en entornos controlados de laboratorio.
- Fine-tuning ligero en tareas especificas: con 2 B de parametros y licencia permisiva, es viable ajustarlo en una sola GPU para dominios concretos (soporte tecnico, clasificacion, extraccion de informacion).
- Inferencia en entornos con recursos limitados (edge computing): despliegue en dispositivos embebidos o servidores de bajas prestaciones donde un modelo de 30 B seria inviable.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 1,2-1,5 GB en cuantizacion Q4_K_M; en torno a 2,5-3 GB en FP16 (aunque el repo es GGUF, el modelo base en safetensors ocupa unos 4 GB).
- GPU recomendadas: cualquier GPU de consumo con 4 GB o mas de VRAM (GTX 1650, RTX 3060, RTX 4060); tambien funciona en CPU pura gracias al formato GGUF.
- Cabe en GPU de consumo: si, en practicamente todas las GPU modernas con 4 GB o mas; tambien en Apple Silicon y en CPU.
- Opciones de despliegue: llama.cpp, Ollama, LM Studio, y runtimes compatibles con GGUF; la etiqueta `endpoints_compatible` sugiere soporte para APIs tipo OpenAI.
- Latencia y throughput estimados: no disponibles. Por tamano, se espera inferencia en tiempo real en CPU moderna y muy rapida en GPU de consumo, pero no hay cifras publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| DistilQwen3-1.7B-uncensored-GGUF | 2,03 B | no disponible | Apache 2.0 | GGUF | Variante uncensored destilada de Qwen3-30B-A3B |
| Qwen3-1.7B (base oficial) | 1,7 B | 32.768 tokens (segun Qwen3) | Apache 2.0 | safetensors, GGUF | Modelo original con alineamiento de seguridad |
| Qwen3-1.7B-Thinking-Distil (mismo autor) | 1,7 B | no disponible | Apache 2.0 | safetensors | Variante con profesor Thinking, 501 descargas |
| LFM2.5-1.2B-Distilled-SFT (mismo autor) | 1,2 B | no disponible | no disponible | safetensors | Alternativa mas pequena del mismo laboratorio |

La comparativa con modelos de terceros no puede completarse con datos de rendimiento porque no hay benchmarks publicados para este modelo. La comparacion se limita a parametros, licencia y formato.

## Limitaciones y advertencias

- Modelo "uncensored": no incorpora los filtros de seguridad del Qwen3 original, por lo que puede generar contenido ofensivo, ilegal o danino; no es apto para aplicaciones de cara al publico sin moderacion adicional.
- Riesgo de alucinacion elevado: la compresion de 30 B a 2 B implica perdida de conocimiento factual; se espera una tasa de alucinacion mayor que la del profesor.
- Contexto no documentado: se desconoce la ventana de contexto efectiva, lo que dificulta planificar tareas de contexto largo.
- Idiomas no documentados: no hay informacion sobre el soporte multilingue real tras la destilacion y el ajuste uncensored.
- Sin benchmarks: no hay evidencia publicada de rendimiento en MMLU, HumanEval, GSM8K ni otras tareas, por lo que las afirmaciones de capacidad no estan verificadas.
- Documentacion metodologica parcial: la model card remite a la del modelo base para la metodologia, y no detalla datos de entrenamiento, tokens ni composicion del dataset.
- Licencia Apache 2.0: permisiva para uso comercial, pero el autor no ofrece garantias ni soporte; el uso en produccion corre por cuenta del integrador.
- Repositorio con pocas senales de validacion: 3 "likes" y 3.950 descargas no indican calidad; conviene evaluar el modelo en el caso de uso concreto antes de adoptarlo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored-GGUF
- Modelo base (safetensors): https://huggingface.co/reaperdoesntknow/DistilQwen3-1.7B-uncensored
- Coleccion DistilQwen: https://huggingface.co/collections/reaperdoesntknow/distilqwen-69bf40ec669117e3f069ef1c
- Perfil del autor: https://huggingface.co/reaperdoesntknow
- Metodologia "Structure Over Scale": https://doi.org/10.57967/hf/8165
- Modelo relacionado Qwen3-1.7B-Thinking-Distil: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Thinking-Distil
- Modelo relacionado LFM2.5-1.2B-Distilled-SFT: https://huggingface.co/reaperdoesntknow/LFM2.5-1.2B-Distilled-SFT
- Modelo relacionado Qwen3-1.7B-Coder-Distilled-SFT: https://huggingface.co/reaperdoesntknow/Qwen3-1.7B-Coder-Distilled-SFT
