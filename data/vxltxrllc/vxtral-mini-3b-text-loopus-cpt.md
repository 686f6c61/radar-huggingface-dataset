# vxltxrllc/vxtral-mini-3b-text-loopus-cpt

## Resumen

vxtral-mini-3b-text-loopus-cpt es un modelo de generacion de texto derivado de mistralai/Voxtral-Mini-3B-2507, publicado por el usuario vxltxrllc bajo licencia Apache 2.0. Se trata de un ajuste fino continuado (continued pre-training, CPT) sobre la rama textual de Voxtral, el modelo multimodal de Mistral AI, con la particularidad de incorporar una arquitectura de profundidad recurrente (recurrent-depth) que da nombre al proyecto "loopus". El modelo conserva la licencia permisiva del original y declara soporte para ocho idiomas: ingles, ruso, aleman, espanol, frances, japones, tailandes y chino.

El modelo tiene 4.015.331.329 parametros reales segun los pesos en safetensors, aunque el nombre comercial lo etiqueta como "3B", reflejando el tamano nominal del Voxtral-Mini original. El repositorio ocupa 8,0 GB y emplea formato safetensors con codigo personalizado (custom_code), lo que implica que requiere confiar en implementaciones remotas para cargarlo con transformers. El acceso esta restringido: es necesario aceptar condiciones en Hugging Face antes de descargarlo.

Su relevancia es limitada pero especifica: se posiciona como un experimento de pre-entrenamiento continuado sobre FineWeb con atencion recurrente en profundidad, una tecnica que busca aumentar la capacidad de razonamiento sin incrementar el numero de parametros. Con solo 24 descargas y 1 like en el momento de la consulta, es un modelo de nicho, probablemente de investigacion, sin validacion externa publicada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer con profundidad recurrente (recurrent-depth), derivada de Voxtral-Mini-3B-2507 |
| Parametros totales | 4.015.331.329 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible (pesos en safetensors; no se documentan GGUF ni cuantizaciones publicadas) |
| Idiomas soportados | en, ru, de, es, fr, ja, th, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (con custom_code, requiere transformers) |

## Arquitectura y entrenamiento

El modelo parte de mistralai/Voxtral-Mini-3B-2507, un modelo multimodal de Mistral AI del que aqui se utiliza unicamente la rama de texto. Sobre esa base se aplica un pre-entrenamiento continuado (CPT) empleando el dataset HuggingFaceFW/fineweb, segun los tags del repositorio. La innovacion declarada es la "recurrent-depth" o profundidad recurrente: en lugar de apilar capas distintas, el modelo reutiliza bloques de forma iterativa para incrementar el computo efectivo por token sin aumentar el numero de parametros. El tag "loopus" hace referencia a esta estrategia de bucles recurrentes.

No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion exacta del dataset mas alla de FineWeb, ni si se aplicaron fases de RLHF, DPO o ajuste por instrucciones. El modelo se etiqueta como "base-model" y "conversational" a la vez, lo que sugiere que conserva cierta capacidad conversacional heredada del Voxtral original, pero no hay documentacion que detalle el pipeline de alineamiento. Tampoco se documentan innovaciones adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto autoregresiva en ocho idiomas (en, ru, de, es, fr, ja, th, zh).
- Capacidad conversacional heredada del modelo base Voxtral, segun el tag "conversational".
- Razonamiento de proposito general derivado del pre-entrenamiento continuado sobre FineWeb.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no documentado; la profundidad recurrente podria favorecerlo, pero no hay evidencia publicada.
- Capacidades multilingues limitadas a los ocho idiomas declarados; no se documenta cobertura adicional.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en esta variante, que es exclusivamente de texto pese a derivar de un modelo multimodal.

## Casos de uso

- Investigacion sobre profundidad recurrente: el modelo sirve como banco de pruebas para estudiar si la reutilizacion de bloques mejora el razonamiento por parametro en comparacion con un transformer estandar del mismo tamano.
- Generacion de texto multilingue de bajo coste: con 4.000 millones de parametros puede desplegarse en una sola GPU consumer para tareas de redaccion y resumen en los ocho idiomas soportados.
- Prototipado de asistentes conversacionales: su tag "conversational" permite experimentar con dialogos multi-turno en entornos de investigacion antes de escalar a modelos mayores.
- Filtrado y aumentacion de datos: al estar pre-entrenado sobre FineWeb, puede emplearse para generar o parafrasear texto de dominio general en pipelines de curacion de datasets.
- Experimentos de ajuste fino: al ser un modelo base con licencia Apache 2.0, es adecuado como punto de partida para fine-tuning supervisado en tareas concretas sin restricciones comerciales.
- Evaluacion comparativa de arquitecturas: util para medir el impacto de la profundidad recurrente frente a modelos densos equivalentes en benchmarks controlados.
- Traduccion automatica de bajo recursos entre los idiomas declarados, especialmente combinaciones con ruso, tailandes o japones donde los modelos pequenos suelen flaquear.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en FP16/BF16: aproximadamente 8 GB solo para pesos, mas overhead de activaciones y cache KV; en la practica, 10-12 GB en una GPU de 12 GB o superior.
- VRAM estimada en cuantizacion de 8 bits: alrededor de 4-5 GB; en 4 bits, 2,5-3 GB, aunque no se publican pesos cuantizados oficiales y habria que generarlos.
- GPU recomendadas: A100 40 GB, H100, L40S para produccion; RTX 4090 (24 GB) o RTX 3090 (24 GB) para experimentacion comoda en precision completa.
- Cabe en GPU consumer: si, en RTX 4090, RTX 3090, RTX 4080 (16 GB) e incluso RTX 4070 Ti (12 GB) en FP16; en GPUs de 8 GB requeriria cuantizacion.
- Opciones de despliegue: transformers con custom_code (obligatorio por el codigo personalizado); vLLM, llama.cpp, Ollama y TGI no estan confirmados para esta arquitectura recurrente y probablemente requieran adaptaciones.
- Latencia y throughput: no disponibles; la profundidad recurrente puede incrementar el coste por token respecto a un transformer denso del mismo tamano, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| vxtral-mini-3b-text-loopus-cpt | 4.015 M | no disponible | Apache 2.0 | Gated en HF, 24 descargas |
| mistralai/Voxtral-Mini-3B-2507 (base) | ~3 B nominales | no disponible en esta ficha | Apache 2.0 | Publico en HF |
| Qwen2.5-3B | 3.090 M | 32.768 tokens | Apache 2.0 | Publico en HF |
| Llama-3.2-3B | 3.210 M | 131.072 tokens | Llama 3.2 Community License | Publico en HF, gated |
| Phi-3.5-mini | 3.820 M | 131.072 tokens | MIT | Publico en HF |

Frente a estos modelos, la propuesta de vxtral destaca unicamente por la profundidad recurrente y por su naturaleza experimental; carece de documentacion de contexto, benchmarks y ecosistema de cuantizaciones, lo que lo situa por detras en madurez frente a Qwen2.5-3B o Phi-3.5-mini para uso en produccion.

## Limitaciones y advertencias

- Acceso restringido: requiere aceptar condiciones en Hugging Face, lo que anade friccion a cualquier despliegue automatizado.
- Codigo personalizado (custom_code): la carga con transformers ejecuta codigo remoto del autor, un riesgo de seguridad que debe evaluarse en entornos de produccion.
- Ausencia total de benchmarks publicados: no hay evidencia de calidad frente a modelos establecidos del mismo tamano.
- Contexto no documentado: se desconoce la ventana efectiva, lo que impide planificar casos de uso con documentos largos.
- Riesgo de alucinacion: como todo modelo de lenguaje de 4.000 millones de parametros, es propenso a generar informacion falsa, especialmente en idiomas de bajos recursos como tailandes o japones.
- Sesgos desconocidos: no se documenta el filtrado del dataset FineWeb ni evaluaciones de sesgo; es probable que herede sesgos del corpus web.
- Madurez del ecosistema: al no haber pesos GGUF ni soporte confirmado en vLLM o llama.cpp, el despliegue eficiente requiere trabajo adicional.
- Licencia Apache 2.0 permite uso comercial, pero la falta de garantias y de documentacion hace aconsejable una evaluacion propia antes de llevarlo a produccion.
- Modelo de nicho con muy poca traccion (24 descargas, 1 like): sin comunidad que reporte errores ni mantenimiento garantizado.

## Enlaces

- Hugging Face: https://huggingface.co/vxltxrllc/vxtral-mini-3b-text-loopus-cpt
- Modelo base: https://huggingface.co/mistralai/Voxtral-Mini-3B-2507
- Modelo base intermedio: https://huggingface.co/vxltxrllc/voxtral-mini-3b-text-llama
- Dataset de entrenamiento: https://huggingface.co/datasets/HuggingFaceFW/fineweb
