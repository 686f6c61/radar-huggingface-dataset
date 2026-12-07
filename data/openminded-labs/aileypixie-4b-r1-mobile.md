# OpenMinded-Labs/AileyPixie-4B-R1-mobile

## Resumen

AileyPixie-4B-R1-mobile es un ajuste fino del modelo google/gemma-4-E4B-it de Google DeepMind, desarrollado por OpenMinded-Labs como la forma "de bolsillo" de su asistente Ailey. El modelo se ejecuta íntegramente en un teléfono Android mediante el runtime LiteRT-LM, sin nube ni cuenta de usuario, y sirve como voz y cerebro del launcher PixiePhone sobre LineageOS, probado en un Pixel 6 Pro. El repositorio contiene un único fichero de 3,65 GB en formato `.litertlm` listo para el runtime de Google.

El ajuste se realizó con DoRA (rank 8, alpha 16) sobre las proyecciones de atención, con el objetivo de inculcar tres cosas: identidad propia (que se reconozca como Ailey Pixie de OpenMinded Labs), un tono breve y cálido apto para síntesis de voz, y capacidad de invocar herramientas del teléfono (alarmas, temporizadores, linterna, llamadas, mensajes, calendario, notas, navegación y búsqueda web) en el formato nativo de tool calling de Gemma 4.

Es relevante ahora porque demuestra un flujo completo de personalización on-device con cuantización int4 escrita directamente en el bundle oficial de Google, manteniendo el resto del fichero byte a byte idéntico. La licencia es Apache 2.0, heredada del modelo base, y los idiomas soportados son alemán (principal) e inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (Gemma 4 E4B, ajuste DoRA sobre atención) |
| Parametros totales | no disponible (modelo base de clase 4B) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (entrenamiento con secuencia de 4096) |
| Tipos de cuantizacion | int4 (códigos escritos en el bundle LiteRT-LM); activaciones FLOAT32 en runtime |
| Idiomas soportados | de (principal), en |
| Licencia | apache-2.0 |
| Formato de pesos | litertlm (LiteRT-LM), fichero `pixie-r1c-step_475.litertlm` de 3,65 GB |

## Arquitectura y entrenamiento

El modelo parte de google/gemma-4-E4B-it, el bundle oficial de Google para LiteRT-LM, y aplica un ajuste DoRA de rank 8 y alpha 16 sobre las proyecciones `q_proj`, `k_proj`, `v_proj` y `o_proj`. El entrenamiento usó learning rate 1e-4, longitud de secuencia 4096 y acumulación de gradiente 2, sobre 2.261 diálogos de entrenamiento y 134 de validación. El checkpoint publicado es el paso 475 de 611 (una época), seleccionado por ser el que mejor equilibraba identidad y menor número de llamadas a herramientas innecesarias, con una pérdida de validación de 0,502.

La composición del dataset se reparte en bloques: 1.195 diálogos de replay para conservar capacidades del modelo base, 369 + 294 de uso de herramientas, 278 de identidad, 120 de consultas de búsqueda web, 70 de peticiones multimedia y 69 de tono. Aproximadamente un tercio de los diálogos de identidad y herramientas incluyen una parte breve de razonamiento. La innovación técnica destacable es la cuantización consciente: los pesos fusionados se escribieron como códigos int4 directamente en el bundle de LiteRT-LM, sobre la misma rejilla fija que vio el entrenamiento, y solo cambiaron los tensores de atención del decodificador; cada tensor escrito se releyó y verificó.

## Capacidades

- Generación de texto conversacional con tono breve, cálido y apto para texto a voz.
- Identidad entrenada: se reconoce como Ailey Pixie de OpenMinded Labs (14–16 de 16 formulaciones en alemán sin system prompt).
- Tool calling en el formato nativo de Gemma 4 para herramientas del teléfono: alarmas, temporizadores, linterna, llamadas, mensajes, calendario, notas, navegación y consultas de búsqueda web.
- Comprensión de imágenes: descripción de capturas de pantalla funcional, con 23–39 s por respuesta en Pixel 6 Pro.
- Razonamiento breve integrado en parte de los diálogos de identidad y herramientas.
- Multilingüe limitado: alemán como idioma principal e inglés funcional, con identidad en inglés más débil.
- No incluye razonamiento largo: las respuestas están pensadas para ser cortas.

## Casos de uso

- Asistente de voz en el propio teléfono: el modelo gestiona conversaciones multi-turno y responde en estilo hablado, adecuado para síntesis de voz, sin enviar audio ni texto a la nube.
- Control del dispositivo por comandos de voz: invoca herramientas nativas (alarmas, temporizadores, linterna, llamadas, mensajes) mediante tool calling en el formato de Gemma 4, con 28 de 28 comandos correctos en las pruebas del autor.
- Launcher personalizado: integración en PixiePhone sobre LineageOS como cerebro del asistente, con persona corta y hora actual inyectadas por la aplicación.
- Descripción de capturas de pantalla: capacidad any-to-any que permite describir imágenes en el dispositivo, útil para accesibilidad o para interpretar la pantalla actual.
- Consultas de búsqueda web: el modelo genera consultas de búsqueda que la aplicación ejecuta, manteniendo el procesamiento local y delegando solo la petición de red.
- Asistente de productividad personal: gestión de calendario y notas mediante herramientas, con contexto de conversación mantenido en el dispositivo.
- Escenario de privacidad estricta: al no requerir cuenta ni nube, encaja en entornos donde los datos no pueden salir del terminal.

## Benchmarks y rendimiento

Resultados medidos por el autor en Pixel 6 Pro con backend GPU y activaciones FLOAT32, decodificación determinista (seed 0, temperatura 0,4):

| Prueba | Resultado |
|---|---|
| Comandos de teléfono vía app PixiePhone | 28/28 |
| Identidad en alemán sin system prompt | correcta |
| Identidad en inglés sin system prompt (14 formulaciones) | 9/14 |
| Comprensión de imágenes (descripción de captura) | funciona, 23–39 s por respuesta |
| Velocidad de prefill | ~50–100 tok/s |
| Velocidad de decodificación | ~3–5 tok/s (conversación en caliente) |
| Tool calls con activaciones FLOAT16 | 22/24 (frente a 24/24 con FLOAT32) |

No se han publicado resultados de benchmarks estándar (MMLU, HumanEval, GSM8K) en la información disponible.

## Requisitos de hardware

- VRAM/almacenamiento: fichero de 3,65 GB; pensado para ejecución en el propio dispositivo móvil, no en GPU de servidor.
- Hardware validado: Pixel 6 Pro con backend GPU de LiteRT-LM 0.20 en Android.
- No cabe en el sentido tradicional de GPU de consumo: el objetivo es un SoC móvil con GPU integrada; no se documentan requisitos para A100, H100 o RTX 4090.
- Despliegue: exclusivamente mediante LiteRT-LM (librería `litert-lm`), cargando el fichero `.litertlm` como el bundle oficial de Gemma 4 E4B, con la misma plantilla de chat y el mismo formato de declaración de herramientas.
- Latencia y throughput: prefill ~50–100 tok/s y decodificación ~3–5 tok/s en Pixel 6 Pro; respuestas de imagen de 23–39 s.
- Nota de runtime: las activaciones FLOAT16 provocaron pérdida de tool calls (22/24 frente a 24/24), por lo que se recomienda FLOAT32.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| AileyPixie-4B-R1-mobile | clase 4B (no disponible) | no disponible | Asistente on-device con tool calling, alemán/inglés | apache-2.0 | Hugging Face, formato litertlm |
| google/gemma-4-E4B-it | clase 4B (no disponible) | no disponible | Modelo base multimodal oficial | Gemma 4 license | Hugging Face, bundle LiteRT-LM |
| Modelos de asistente on-device de clase 4B | no disponible | no disponible | Asistentes móviles genéricos | variable | no disponible |

La comparación cuantitativa con alternativas de la misma categoría no está disponible en la información proporcionada; el único punto de referencia directo es el modelo base, del que este ajuste se diferencia por identidad, tono y herramientas, no por tamaño ni contexto.

## Limitaciones y advertencias

- Silencio tras resultado de herramienta: en 76 de 78 turnos con herramienta en el teléfono, el modelo terminó el turno sin escribir frase después de la respuesta de la herramienta. Causa: 461 de 741 ejemplos de herramienta en entrenamiento acababan en la llamada desnuda. La app construye la respuesta a partir de la frase de la propia herramienta; en otros entornos hay que replicar esto o se obtendrán seguimientos vacíos.
- Impulso de herramienta: con una lista de herramientas presente tiende a llamar a una incluso para preguntas de conocimiento. La app aplica un veto determinista y bloquea tokens de herramienta sin disparador, lo que elevó las respuestas de conocimiento de 3/16 a 13/16.
- Identidad en inglés más débil que en alemán: 9/14 formulaciones sin system prompt; preguntas como "What's your name?" o "Are you ChatGPT?" siguen respondiendo "Gemma 4 by Google DeepMind".
- Nombres truncados en GPU: la ruta GPU a veces pierde un token y convierte "A!ley Pixie" en "A!ley Pix"; es un problema de LiteRT-LM (issue google-ai-edge/LiteRT-LM#2202), no de los pesos.
- Aritmética y hechos: como cualquier modelo de clase 4B puede equivocarse; la app deriva cálculos y meteorología a herramientas deterministas.
- Sin razonamiento largo: R1 no está diseñado para cadenas de razonamiento extensas; las respuestas son cortas por diseño.
- Sesgos: no se documentan sesgos específicos más allá de los heredados del modelo base.
- Licencia: Apache 2.0 permite uso comercial, pero se debe respetar la licencia de Gemma 4 del modelo base y la atribución a Google DeepMind; Ailey, Ailey Pixie y PixiePhone son marcas de OpenMinded Labs.
- Idiomas: cobertura limitada a alemán e inglés; no se garantiza calidad en otros idiomas.
- Madurez: repositorio con 0 descargas y 0 likes en el momento de la consulta, creado y actualizado el 2026-12-06; uso en producción bajo propia responsabilidad.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenMinded-Labs/AileyPixie-4B-R1-mobile
- Modelo base: https://huggingface.co/google/gemma-4-E4B-it
- Runtime LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
- Issue de LiteRT-LM sobre tokens perdidos en GPU: https://github.com/google-ai-edge/LiteRT-LM/issues/2202
- Licencia de Gemma 4: https://ai.google.dev/gemma/docs/gemma_4_license
