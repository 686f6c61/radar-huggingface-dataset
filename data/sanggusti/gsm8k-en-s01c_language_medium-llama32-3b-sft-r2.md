# sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r2

## Resumen

Este repositorio contiene un ajuste fino supervisado (SFT) del modelo Llama 3.2 de 3B parametros, publicado por el usuario sanggusti bajo el identificador `sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r2`. El nombre sugiere un entrenamiento orientado a tareas de razonamiento matematico sobre el conjunto de datos GSM8K en ingles, con una variante de configuracion denominada "language_medium" y una segunda iteracion (r2). Se distribuye en formato safetensors y es compatible con la libreria transformers y text-generation-inference.

El modelo hereda la arquitectura transformer decoder-only de Llama 3.2 3B, con 3.212.749.824 parametros totales segun los pesos publicados y un tamano de repositorio de 6,5 GB. La model card esta generada automaticamente y no aporta informacion sobre datos de entrenamiento, hiperparametros, licencia ni evaluacion, por lo que la mayoria de especificaciones tecnicas deben considerarse no disponibles.

Su relevancia es limitada y de nicho: se trata de un experimento de ajuste fino de un modelo pequeno para aritmetica y razonamiento de varios pasos, sin descargas ni validacion publica en el momento de la consulta. Resulta util como referencia para quienes investigan el ajuste de Llama 3.2 3B en dominios matematicos, pero no como modelo listo para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Llama 3.2 3B), ajustado con SFT mediante TRL |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF no publicadas) |
| Idiomas soportados | no disponible (el nombre del repositorio sugiere entrenamiento en ingles) |
| Licencia | no disponible |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura de base es la de Llama 3.2 3B: un transformer decoder-only con atencion por grupos (GQA) y tokenizador propio de la familia Llama 3. Sobre esta base se ha aplicado un ajuste fino supervisado (SFT) usando la libreria TRL, segun las etiquetas del repositorio. El identificador indica que el entrenamiento se realizo sobre GSM8K en ingles, con una configuracion "language_medium" y en su segunda ronda (r2), aunque no se especifican el numero de tokens, la composicion del dataset, el uso de RLHF/DPO ni los hiperparametros de entrenamiento.

No hay informacion sobre innovaciones tecnicas adicionales (decodificacion especulativa, atencion lineal, mezcla de expertos) ni sobre el proceso de preprocesamiento de datos. La model card es una plantilla automatica sin contenido tecnico cumplimentado, por lo que cualquier detalle sobre el entrenamiento debe considerarse no disponible.

## Capacidades

- Generacion de texto conversacional, heredada de la base Llama 3.2 3B.
- Razonamiento aritmetico y resolucion de problemas de varios pasos, presumiblemente reforzado por el ajuste sobre GSM8K.
- Generacion de codigo basica, limitada por el tamano del modelo base.
- Soporte de tool calling: no confirmado en la informacion disponible.
- Soporte de agentes y razonamiento multi-paso: no confirmado; el ajuste en GSM8K sugiere cierta capacidad de cadena de razonamiento, pero sin validacion publica.
- Capacidades multilingues: no disponibles; el entrenamiento parece centrado en ingles.
- Capacidades especiales (modo thinking, vision, audio): no disponibles.

## Casos de uso

- Investigacion sobre ajuste fino en razonamiento matematico: el modelo sirve como punto de partida para reproducir o comparar experimentos de SFT sobre GSM8K con Llama 3.2 3B, dado que el identificador documenta la configuracion empleada.
- Prototipado de tutores de matematicas: se puede desplegar en entornos de laboratorio para generar explicaciones paso a paso de problemas aritmeticos en ingles, aunque requiere validacion manual por la ausencia de benchmarks.
- Evaluacion de tecnicas de cuantizacion: al ser un modelo de 3B, permite probar cuantizaciones a 4 y 8 bits en GPUs de consumo y medir la degradacion en tareas de razonamiento.
- Generacion de datasets sinteticos de problemas matematicos: puede usarse para producir variaciones de enunciados GSM8K que alimenten pipelines de entrenamiento posteriores, con filtrado humano.
- Baseline en experimentos de alineacion: util como referencia SFT frente a variantes con DPO o RLHF en estudios academicos sobre modelos pequenos.
- Despliegue educativo en entornos con recursos limitados: su tamano permite ejecutarlo en una unica GPU consumer para demostraciones de razonamiento automatico en asignaturas de introduccion a la IA.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 6,5 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica se recomiendan 10-12 GB.
- VRAM estimada en cuantizacion 8 bits: alrededor de 3,5-4 GB de pesos, con 6-8 GB totales recomendados.
- VRAM estimada en cuantizacion 4 bits: alrededor de 2-2,5 GB de pesos, con 4-6 GB totales recomendados.
- GPU recomendadas: A100, H100 o L40S para despliegue en servidor; RTX 4090, RTX 4080 o RTX 3090 para estaciones de trabajo.
- Cabe en GPU consumer: si, en tarjetas con al menos 8 GB de VRAM en FP16 y desde 6 GB en cuantizacion 4 bits (RTX 3060, RTX 4060 Ti, RTX 4070, etc.).
- Opciones de despliegue: transformers, text-generation-inference (TGI), vLLM y llama.cpp/Ollama previa conversion a GGUF (no publicada en el repositorio).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r2 | 3,21 B | no disponible | no disponible | Hugging Face, 0 descargas | Ajuste SFT sobre GSM8K, sin benchmarks |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 K (segun model card oficial) | Llama 3.2 Community License | Hugging Face, ampliamente usado | Modelo base oficial con instrucciones y benchmarks publicados |
| Qwen2.5-3B-Instruct | 3,09 B | 32 K (segun model card oficial) | Apache 2.0 | Hugging Face, muy descargado | Alternativa abierta con licencia permisiva y buen rendimiento en matematicas |

La comparacion directa de rendimiento no es posible porque el modelo de sanggusti no publica resultados de evaluacion. Frente a las alternativas, la principal diferencia es la licencia no declarada y la ausencia de validacion, lo que limita su uso en produccion.

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al derivar de Llama 3.2 3B, hereda los sesgos del modelo base, no evaluados en esta variante.
- Riesgo de alucinacion: elevado en tareas fuera del dominio matematico de entrenamiento y sin evaluacion publica que lo acote.
- Limitaciones de contexto o idioma: la longitud de contexto no esta declarada y el ajuste parece centrado en ingles, lo que reduce su utilidad en castellano.
- Restricciones de licencia: la licencia no esta especificada, por lo que no se puede asumir uso comercial; ademas, al derivar de Llama 3.2, podrian aplicar las restricciones de la Llama 3.2 Community License del modelo base.
- Caveats para produccion: sin benchmarks, sin model card tecnica, sin descargas ni validacion de la comunidad; no recomendado para despliegues en produccion sin evaluacion propia.
- Trazabilidad: el autor no documenta datos de entrenamiento, hiperparametros ni procedencia del dataset GSM8K utilizado.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/sanggusti/gsm8k-en-s01c_language_medium-llama32-3b-sft-r2
- Modelo base Llama 3.2 3B (referencia): https://huggingface.co/meta-llama/Llama-3.2-3B
- Libreria TRL utilizada en el ajuste: https://github.com/huggingface/trl
- Dataset GSM8K (referencia): https://huggingface.co/datasets/openai/gsm8k
- Calculadora de impacto de carbono citada en la model card: https://mlco2.github.io/impact
- Paper de Lacoste et al. (2019) citado en la model card: https://arxiv.org/abs/1910.09700
