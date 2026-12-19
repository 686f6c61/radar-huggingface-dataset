# yashz71/Qwen-3B-CyberSec-LoRa-V2

## Resumen

Qwen-3B-CyberSec-LoRa-V2 es un ajuste fino (fine-tuning) del modelo Qwen2.5-Coder-3B-Instruct en su version cuantizada a 4 bits, realizado por el usuario yashz71 y publicado en Hugging Face. El nombre sugiere una especializacion en ciberseguridad, aunque la model card no documenta el dataset de entrenamiento ni el procedimiento seguido. El modelo se distribuye bajo licencia Apache 2.0 y esta orientado a generacion de texto en ingles.

El modelo parte de la familia Qwen2.5-Coder, una arquitectura transformer decoder-only de 3.000 millones de parametros desarrollada por Alibaba Cloud, conocida por su buen rendimiento en tareas de codigo. El ajuste se realizo con Unsloth, una libreria de entrenamiento optimizada que reduce el uso de memoria y acelera el proceso. Al estar entrenado sobre una version bnb-4bit del modelo base, los pesos resultantes son un adaptador LoRA o un modelo fusionado derivado de esa cuantizacion.

La relevancia de esta ficha es limitada: el repositorio tiene 0 descargas y 0 likes, ocupa solo 0,1 GB (compatible con un adaptador LoRA o pesos cuantizados), y la model card no aporta informacion sobre datos de entrenamiento, benchmarks ni capacidades especificas. Se trata de un modelo experimental de un autor individual, no de un lanzamiento oficial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (Qwen2) |
| Parametros totales | 3.000 millones (heredados del modelo base Qwen2.5-Coder-3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (el modelo base Qwen2.5-Coder-3B soporta hasta 32.768 tokens, pero no se confirma para este ajuste) |
| Tipos de cuantizacion | No disponible (entrenado sobre base bnb-4bit; el repo pesa 0,1 GB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | Safetensors |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura Qwen2 de Qwen2.5-Coder-3B-Instruct: un transformer decoder-only con atencion por ventana deslizante, RoPE (Rotary Position Embedding) y normalizacion RMSNorm. El modelo base fue preentrenado por Alibaba Cloud con un corpus masivo que incluye codigo y texto en ingles, y posteriormente ajustado con instrucciones (SFT) y preferencias.

El ajuste fino de yashz71 se realizo con Unsloth y TRL sobre la version `unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit`, que es una cuantizacion de 4 bits del modelo base. No se documenta el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. El nombre "CyberSec" sugiere que el dataset de ajuste contiene material de ciberseguridad, pero no hay evidencia en la model card que lo confirme. El tamano del repositorio (0,1 GB) es consistente con un adaptador LoRA o con pesos cuantizados, no con un modelo completo en precision completa (que ocuparia aproximadamente 6 GB en fp16).

## Capacidades

- Generacion de texto en ingles, heredada del modelo base Qwen2.5-Coder.
- Generacion y comprension de codigo en multiples lenguajes de programacion (capacidad del modelo base).
- Razonamiento matematico y logico basico (capacidad del modelo base).
- Soporte de tool calling y function calling (capacidad del modelo base Qwen2.5-Coder-Instruct).
- Capacidad de seguir instrucciones en formato chat (heredada del modelo base Instruct).
- Especializacion en ciberseguridad: no confirmada documentalmente; solo sugerida por el nombre del modelo.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio: no disponible.

## Casos de uso

- Asistencia en revision de codigo con foco en seguridad: el modelo puede analizar fragmentos de codigo y sugerir correcciones, aprovechando su base Qwen2.5-Coder y el supuesto ajuste en ciberseguridad. Adecuado para prototipos, no para produccion sin validacion.
- Generacion de scripts de analisis de vulnerabilidades: util para crear scripts de reconocimiento o automatizacion en entornos de laboratorio controlados, dado el supuesto sesgo hacia ciberseguridad.
- Educacion en seguridad informatica: el modelo puede explicar conceptos basicos de vulnerabilidades y contramedidas en ingles, aunque requiere supervision por el riesgo de alucinacion.
- Chatbot tecnico de soporte en ingles: el modelo base Qwen2.5-Coder-Instruct tiene capacidad de conversacion multi-turno; este ajuste podria usarse para preguntas tecnicas de seguridad.
- Generacion de codigo en pipelines de CI/CD: al heredar el soporte de tool calling del modelo base, puede integrarse en flujos automatizados de revision estatica, aunque su tamano reducido limita la complejidad de las tareas.
- Prototipado rapido en entornos con recursos limitados: con 3.000 millones de parametros y pesos cuantizados, puede ejecutarse en GPU de consumo para experimentacion local.
- Fine-tuning adicional: al ser un modelo pequeno y con licencia Apache 2.0, sirve como punto de partida para otros ajustes en dominios especificos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 2-3 GB en cuantizacion 4 bits (el repo pesa 0,1 GB, lo que sugiere un adaptador LoRA que debe combinarse con el modelo base cuantizado); en fp16 el modelo base de 3B requiere unos 6-7 GB.
- GPU recomendadas: RTX 3060 12 GB, RTX 4070, RTX 4090 para inferencia local; A100 o H100 no son necesarias para un modelo de 3B.
- Cabe en GPU de consumo: si, en cualquier GPU con al menos 4-6 GB de VRAM (RTX 3050 8 GB, RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: transformers, text-generation-inference (TGI), llama.cpp (si se convierte a GGUF), Ollama (previa conversion), vLLM (compatible con Qwen2).
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen-3B-CyberSec-LoRa-V2 | 3B | No disponible | Apache 2.0 | Hugging Face (0 descargas) |
| Qwen2.5-Coder-3B-Instruct | 3B | 32.768 tokens | Apache 2.0 | Hugging Face (oficial, ampliamente usado) |
| DeepSeek-Coder-1.3B-Instruct | 1.3B | 16.384 tokens | DeepSeek License | Hugging Face |
| CodeLlama-7B-Instruct | 7B | 16.384 tokens | Llama 2 License | Hugging Face |

El modelo de yashz71 es un ajuste derivado de Qwen2.5-Coder-3B-Instruct, por lo que su rendimiento base es equivalente al de este ultimo, con el posible sesgo hacia ciberseguridad no verificado. Frente a DeepSeek-Coder-1.3B, tiene mas parametros pero menos documentacion; frente a CodeLlama-7B, es mas ligero y con licencia mas permisiva (Apache 2.0 frente a Llama 2).

## Limitaciones y advertencias

- Sesgos conocidos: no documentados; al ser un ajuste no verificado, puede heredar sesgos del modelo base y del dataset de ajuste desconocido.
- Riesgo de alucinacion: alto en un modelo de 3B sin benchmarks publicados; especialmente preocupante en ciberseguridad, donde respuestas incorrectas pueden tener consecuencias graves.
- Limitaciones de contexto o idioma: solo ingles segun la model card; la longitud de contexto no esta confirmada para este ajuste.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el modelo base Qwen2.5-Coder tambien es Apache 2.0, por lo que no hay restricciones adicionales conocidas.
- Caveats para produccion: el modelo tiene 0 descargas y 0 likes, no hay benchmarks, no se documenta el dataset de entrenamiento y el autor es individual. No se recomienda su uso en produccion sin una evaluacion exhaustiva propia.
- El ajuste se realizo sobre una version cuantizada a 4 bits del modelo base, lo que puede degradar la calidad respecto al modelo original en fp16.
- El nombre "CyberSec" no esta respaldado por documentacion tecnica; no hay evidencia de que el modelo tenga capacidades superiores en ciberseguridad frente al modelo base.

## Enlaces

- Hugging Face: https://huggingface.co/yashz71/Qwen-3B-CyberSec-LoRa-V2
- Modelo base: https://huggingface.co/unsloth/Qwen2.5-Coder-3B-Instruct-bnb-4bit
- Unsloth: https://github.com/unslothai/unsloth
- Qwen2.5-Coder (modelo original): https://huggingface.co/Qwen/Qwen2.5-Coder-3B-Instruct
