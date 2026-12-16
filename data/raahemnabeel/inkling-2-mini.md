# raahemnabeel/inkling-2-mini

## Resumen

inkling-2-mini es un paquete de despliegue publicado por el usuario raahemnabeel que sirve el modelo thinkingmachines/Inkling-2-Mini de Thinking Machines Lab sobre hardware Tenstorrent (p150, p150x2, p150x4, p300 y p300x2). No es un modelo nuevo: los pesos son los originales sin modificar, empaquetados con tt-model-manager 0.1.0 (esquema de manifiesto 5.1) para ejecutarse mediante vLLM con un plugin específico de Tenstorrent.

El modelo subyacente es un mixture-of-experts con bucles (looped MoE) de 26.400 millones de parámetros totales y 3.400 millones activos por token. Consta de 24 capas, de las cuales 12 se ejecutan tres pasadas, con 128 expertos enrutados y top-8, atención con ventana deslizante y global con sesgo de posición relativa, y entrada de imagen. El contexto máximo alcanza 1.048.576 tokens en los perfiles de 4 dies.

Su relevancia radica en que demuestra la portabilidad de un modelo MoE de gran tamaño a aceleradores Tenstorrent con decodificación especulativa nativa (borrador DSpark del propio checkpoint), caché de prefijos, muestreo en dispositivo, razonamiento y tool calling, todo expuesto a través de una API compatible con OpenAI.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE con bucles (looped MoE), 24 capas (12 con tres pasadas), 128 expertos enrutados top-8, atención sliding-window y global con sesgo de posición relativa |
| Parametros totales | 26,4B |
| Parametros activos | 3,4B |
| Longitud de contexto | 1.048.576 tokens (perfiles p300x2 y p150x4); 491.520 (p300 y p150x2); 32.768 (p150); 57.344 (p150-long) |
| Tipos de cuantizacion | Expertos enrutados en bfp8 (decuantizados desde NVFP4/MXFP8 del checkpoint); KV cache en bf16 |
| Idiomas soportados | no disponible (la model card menciona chat en tres idiomas en la evaluación) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (checkpoint original de thinkingmachines/Inkling-2-Mini, commit ed40e7da625f594fc9c4990f5f66be24873c22d7); borrador mtp.safetensors |

## Arquitectura y entrenamiento

Inkling-2-Mini es un modelo MoE con una peculiaridad estructural: de sus 24 capas, 12 se ejecutan tres veces, lo que introduce capacidad de cómputo recurrente sin aumentar el número de capas. Cada token activa 3,4B de parámetros de un total de 26,4B, repartidos entre 128 expertos enrutados con top-8. La atención combina ventana deslizante con atención global y utiliza sesgo de posición relativa en lugar de codificaciones posicionales absolutas. El modelo admite entrada de imagen además de texto.

El entrenamiento y la evaluación del modelo original corresponden a Thinking Machines Lab; esta ficha describe el empaquetado de raahemnabeel, que no altera los pesos. El paquete incluye un borrador de decodificación especulativa DSpark (mtp.safetensors) con 3 borradores por pasada cuando un único usuario está decodificando, con aceptación bajo la regla estándar min(1, p/q) para preservar la distribución del modelo objetivo. No se dispone de datos sobre número de tokens de entrenamiento, composición del dataset ni uso de RLHF o DPO.

## Capacidades

- Generación de texto y razonamiento con modo de pensamiento activado por defecto (effort 0.9), que puede consumir entre 10.000 y 50.000 tokens en preguntas difíciles; desactivable mediante `chat_template_kwargs` con `reasoning_effort` a "none" o un valor entre 0.0 y 0.99.
- Generación de código y resolución de problemas de programación competitiva, según los textos de evaluación mencionados en la model card.
- Entrada de imágenes en mensajes de chat como partes `image_url`, varias por mensaje e intercaladas con texto, hasta 4.095 tokens de imagen por imagen (un token por parche de 40x40 píxeles); las imágenes mayores se rechazan con HTTP 400. El perfil p150-long es solo texto.
- Tool calling habilitado con el parser `--tool-call-parser inkling`: las peticiones con `tools` devuelven `tool_calls` y `finish_reason: tool_calls`.
- Separación del razonamiento mediante `--reasoning_parser inkling`: el texto de pensamiento llega en el campo `reasoning`, aparte de `content`.
- Decodificación especulativa con el borrador DSpark cuando hay un único usuario decodificando; con más peticiones simultáneas se decodifica un token por paso para todas.
- Caché de prefijos: prompts de 512 tokens o más dejan una instantánea en su último límite de 64 tokens, reutilizable en peticiones posteriores con el mismo prefijo (16 instantáneas en 2 y 4 dies, 1 en un die, expulsión LRU).
- Servidor compatible con la API de OpenAI en el puerto 20000 (chat completions, completions y /v1/models), con el identificador de modelo `thinkingmachines/Inkling-2-Mini`.
- Concurrencia máxima según perfil: 32 secuencias en 4 dies, 16 en 2 dies y 8 en 1 die.

## Casos de uso

- Asistente de chat y razonamiento de largo alcance: el modelo razona antes de responder y puede consumir decenas de miles de tokens en preguntas complejas, por lo que encaja en escenarios donde se requiere análisis profundo con `max_tokens` amplio (la evaluación usa 65.536).
- Análisis de documentos largos: con hasta 1.048.576 tokens de contexto en los perfiles de 4 dies y caché de prefijos, varias preguntas sucesivas sobre el mismo documento reutilizan la instantánea del prefijo sin reprocesarlo.
- Generación de código en pipelines de desarrollo: el soporte de tool calling y la salida separada de razonamiento permiten integrarlo en flujos de CI/CD o asistentes de IDE que necesitan invocar herramientas y registrar el razonamiento aparte.
- Agentes multi-paso: la combinación de `tool_calls` con `finish_reason: tool_calls`, contexto de un millón de tokens y razonamiento configurable lo hace adecuado para agentes que encadenan llamadas a herramientas sobre estado acumulado.
- Atención al cliente multimodal: admite imágenes intercaladas con texto (hasta 4.095 tokens por imagen) y hasta 32 usuarios concurrentes en 4 dies, lo que permite gestionar conversaciones multi-turno con capturas o documentos adjuntos.
- Evaluación y desarrollo sobre hardware Tenstorrent: el paquete permite probar un MoE de 26,4B en aceleradores p150 y p300 mediante `tt serve`, sin necesidad de GPUs, con perfiles que escalan desde un die (32.768 tokens de contexto) hasta cuatro dies (1.048.576).
- Despliegue en entornos con requisitos de licencia permisiva: la licencia apache-2.0 del paquete y del modelo base facilita su uso comercial y su redistribución.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una evaluación de precisión mediante teacher forcing contra el modelo de Hugging Face (transformers 5.24, CPU) sobre 8 textos reservados (chat en tres idiomas, código, documentación y programación competitiva), con métricas de acuerdo top-1, acuerdo top-1 en tokens confiables y KL sobre el top 32 de la referencia, pero la tabla de resultados aparece truncada en la información proporcionada.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent p150, p150x2, p150x4, p300 y p300x2. No se indican requisitos de GPU convencional.
- Perfil p150 (1 die): 8 secuencias, contexto de 32.768 tokens; los expertos en bfp8 ocupan 27 de los 31,5 GiB del die. Decodificación especulativa en todas las longitudes.
- Perfil p150-long (1 die): 8 secuencias, contexto de 57.344 tokens, solo texto, sin decodificación especulativa.
- Perfil p300 (2 dies, tensor parallel 2): 16 secuencias compartiendo 491.520 tokens de contexto.
- Perfil p150x2 (2 dies): misma configuración que p300.
- Perfil p300x2 (4 dies, tensor parallel 4): 32 secuencias compartiendo un pool de KV de 1,7M tokens, hasta 1.048.576 tokens por petición; es el perfil más rápido.
- Perfil p150x4 (4 dies): misma configuración que p300x2.
- Despliegue: `tt serve raahemnabeel/inkling-2-mini` (requiere Tenstorrent CLI y Docker) o `tt-model serve raahemnabeel/inkling-2-mini`. El arranque inicial compila kernels para el dispositivo y tarda varios minutos.
- Latencia y throughput: no disponible. La model card solo indica que p300x2 es el perfil más rápido y que la decodificación especulativa solo se aplica cuando hay un único usuario decodificando.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo en la información proporcionada, por lo que la comparación se limita a características estructurales frente a otros MoE de tamaño similar.

| Modelo | Parametros totales / activos | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Inkling-2-Mini (paquete raahemnabeel) | 26,4B / 3,4B | hasta 1.048.576 | apache-2.0 | Looped MoE, entrada de imagen, orientado a Tenstorrent |
| Alternativas de la misma categoría | no disponible | no disponible | no disponible | No se han proporcionado datos de modelos comparables |

## Limitaciones y advertencias

- El modelo razona por defecto con effort 0.9 y puede consumir entre 10.000 y 50.000 tokens en preguntas difíciles; con `max_tokens` de 16.384 aproximadamente 1 de cada 6 respuestas sobre documentos largos se corta antes de responder. Es necesario ampliar `max_tokens` o reducir `reasoning_effort`.
- El perfil p150-long es solo texto: no admite entrada de imagen.
- En el perfil p150 (un die) el contexto se limita a 32.768 tokens y los expertos en bfp8 ocupan 27 de los 31,5 GiB disponibles, lo que restringe el margen de memoria.
- La decodificación especulativa solo se activa cuando hay un único usuario decodificando; con concurrencia se pierde esa aceleración.
- Las imágenes de más de 4.095 tokens (parches de 40x40 píxeles) se rechazan con HTTP 400.
- Los expertos se decuantizan desde NVFP4/MXFP8 a bfp8, lo que introduce una pérdida de precisión respecto al checkpoint original; la magnitud de esa pérdida no está cuantificada en la información disponible.
- No hay datos publicados sobre sesgos, tasas de alucinación ni cobertura de idiomas.
- El paquete depende de hardware Tenstorrent, la CLI `tt`, Docker y un plugin de vLLM; no es un despliegue estándar sobre GPU.
- La licencia apache-2.0 es permisiva para uso comercial, pero conviene verificar las condiciones del modelo base thinkingmachines/Inkling-2-Mini en su propia model card.

## Enlaces

- Paquete en Hugging Face: https://huggingface.co/raahemnabeel/inkling-2-mini
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- tt-model-manager: https://github.com/tenstorrent/tt-model-manager
- Tenstorrent CLI (prerrequisitos): https://github.com/tenstorrent/tt-cli/blob/main/docs/prerequisites.md
