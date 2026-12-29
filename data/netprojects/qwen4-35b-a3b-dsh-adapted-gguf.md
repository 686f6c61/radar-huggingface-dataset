# netprojects/Qwen4-35B-A3B-dsh-adapted-GGUF

## Resumen

`netprojects/Qwen4-35B-A3B-dsh-adapted-GGUF` es una colección de cuantizaciones GGUF del modelo Qwen4-35B-A3B de Qwen al que se le ha fusionado el adaptador *dsh* (DeepSeek Harness) desarrollado por Harness Hub. El resultado es un modelo listo para ejecutarse en llama.cpp y las aplicaciones construidas sobre él, sin necesidad de cargar el adaptador por separado. Qwen4-35B-A3B es un transformer MoE con 56.376.690.560 parámetros totales en pesos completos según los metadatos del Hub y una ventana de contexto configurable de hasta 262.144 tokens en los ejemplos de despliegue del autor.

El adaptador dsh ajusta el comportamiento del modelo cuando actúa como cerebro detrás de la herramienta DeepSeek Harness (`dsh`) en los niveles de esfuerzo de razonamiento `low`, `high` y `xhigh`. Según Harness Hub, medido sobre el modelo sin cuantizar bajo dsh 0.2.2-rc.1, el adaptador reduce los tokens de salida por intento resuelto entre un 33 % y un 41 % en `low` y `high`, y alrededor de un 10 % en `xhigh`, además de entre un 11 % y un 24 % menos de llamadas a herramientas. La contrapartida es una ligera pérdida de precisión en dos de los seis ajustes medidos.

La relevancia de esta publicación es doble: por un lado, ofrece builds GGUF listos para consumir con cuantización LayerFit (Q3_K_XL y Q4_K_XL) y una matriz de importancia propia; por otro, permite levantar un servidor local compatible con la API de OpenAI (`llama-server`) que sirve como backend de un agente de código con esfuerzo de razonamiento ajustable y entrada de imagen mediante `mmproj`.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (familia Qwen4, según tags del Hub) |
| Parametros totales | 56.376.690.560 (metadatos Hub); 35B nominales en el nombre del modelo |
| Parametros activos | 3B (según denominación A3B del nombre) |
| Longitud de contexto | Hasta 262.144 tokens (configuración de ejemplo del autor); probado a 16K y 32K |
| Tipos de cuantizacion | GGUF: LayerFit-Q3_K_XL (30,9 GB), Q4_K_XL (38,8 GB); `mmproj` en BF16 (0,9 GB) |
| Idiomas soportados | No disponible en la model card (la evaluación KL se hizo en cinco idiomas no especificados) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp), con `mmproj` separado para visión |

## Arquitectura y entrenamiento

El modelo base es `Qwen/Qwen4-35B-A3B` (revisión `e45bb952`, con pesos MTP actualizados). Sobre sus pesos BF16 se fusionó el adaptador de `harness-hub/Qwen4-35B-A3B-dsh-adapted` (revisión `fba17da0`) mediante la operación W + (alpha/r)·B·A en float32, aplicada a las 40 proyecciones de atención que entrena el adaptador. El adaptador se entrenó para trabajar con dsh 0.2.2-rc.1 en tres niveles de esfuerzo de razonamiento (low, high, xhigh), con búsqueda y descarga web desactivadas durante el entrenamiento, según indica el autor. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se empleó RLHF o DPO.

La cuantización utilizada está desarrollada por netprojects y se apoya en dos elementos: una matriz de importancia propia para Qwen4 generada con texto general de calibración (300 ventanas de 512 tokens) y el formato LayerFit-XL, que sigue el diseño por tensor de Unsloth para Qwen4. Los archivos publicados muestran una divergencia KL media frente al modelo BF16 fusionado de 0,094 (Q3_K_XL) y 0,053 (Q4_K_XL), medida sobre texto de prueba en 8 dominios y 5 idiomas (49 ventanas de 512 tokens) con llama.cpp b12974. La tabla de n-gramas del modelo puede mantenerse en SSD con `--lazy-mode on`, lo que reduce el consumo de memoria respecto al tamaño del archivo.

## Capacidades

- Generación de texto conversacional y razonamiento con niveles de esfuerzo configurables (`low`, `high`, `xhigh`) vía `chat_template_kwargs`.
- Soporte de tool calling / function calling, verificado en las pruebas de subida de llama-server (llamada a herramienta con devolución del resultado).
- Integración como backend de agentes: perfil preparado para DeepSeek Harness (`dsh`) mediante la API OpenAI de `llama-server`.
- Multimodalidad de texto e imagen: entrada de imagen mediante el archivo `mmproj-Qwen4-35B-A3B-BF16.gguf` y el flag `--mmproj` (tres preguntas de prueba de imagen superadas por el autor).
- Modo thinking activable (`enable_thinking: true`) y etiquetas think gestionadas por la plantilla de chat de Qwen4.
- Capacidad de razonamiento multilengüe según la evaluación KL en cinco idiomas; los idiomas concretos no están listados.

## Casos de uso

- Agentes de código autónomos en local: el modelo puede conectarse a `dsh 0.2.2-rc.1` como proveedor `openai-completions` en `http://localhost:8000/v1`, con `contextWindow: 262144` y `maxTokens: 65536`, lo que permite ejecutar tareas largas de edición e inspección de repositorios sin salir de la máquina.
- Automatización de tareas de terminal: la reducción del 33–41 % de tokens de salida por intento resuelto en Terminal-Bench 2.1 (nivel `low` y `high`) lo hace adecuado para bucles de ejecución de comandos donde cada llamada adicional cuesta latencia y cuota.
- Automatización de mantenimiento en repositorios SWE-bench Pro: con menor número de llamadas a herramientas por intento resuelto (11–24 % menos según Harness Hub), encaja en pipelines donde el presupuesto de interacciones con herramientas es limitado.
- Gestión de tickets con capturas de pantalla: la combinación de contexto largo (hasta 262K tokens) y entrada de imagen permite procesar informes de error que incluyen screenshots junto con historial de conversación.
- Asistente de documentación técnica multilingüe: la evaluación KL en cinco idiomas indica que el modelo mantiene su calidad tras la cuantización en varios idiomas, útil para bases de conocimiento internas.
- Prototipado de agentes en un Mac de 48 GB: el archivo Q4_K_XL (38,8 GB) cabe en un Mac de 48 GB con el modelo de n-gramas en SSD y deja margen para sistema y aplicaciones, sirviendo como plataforma de pruebas de prompts y herramientas before de llevar el flujo a producción.
- Evaluación de eficiencia de agentes: el ejemplo de nivel de razonamiento por petición (`reasoning_effort`) permite medir el coste en tokens de cada nivel antes de fijar la configuración definitiva de producción.

## Benchmarks y rendimiento

Los datos publicados por Harness Hub corresponden al modelo sin cuantizar bajo dsh 0.2.2-rc.1, no a los archivos GGUF de este repositorio. Comparan el modelo adaptado frente al base Qwen4-35B-A3B:

| Metrica | low | high | xhigh |
|---|---|---|---|
| Tokens de salida por intento resuelto | −33 % a −41 % | −33 % a −41 % | ≈ −10 % |
| Llamadas a herramienta por intento resuelto | −11 % a −24 % | −11 % a −24 % | −11 % a −24 % |
| SWE-bench Pro (puntos) | −7,3 (IC 95 %: −14,7 a −0,7) | Sin cambio significativo | Sin cambio significativo |
| Terminal-Bench 2.1 (puntos) | Sin cambio significativo | Sin cambio significativo | −6,1 (IC 95 %: −11,3 a −0,8) |

Resultados de los propios archivos GGUF en GSM8K (50 preguntas, thinking desactivado) y divergencia KL frente al BF16 fusionado:

| Archivo | KL (8 dominios, 5 idiomas) | Aciertos GSM8K (de 50) | Memoria pico en prueba (contexto 16K) |
|---|---|---|---|
| LayerFit-Q3_K_XL | 0,094 | 47 | 20 GB |
| Q4_K_XL | 0,053 | 48 | 26 GB |

El propio autor advierte que la prueba de GSM8K es pequeña y que una diferencia de uno o dos aciertos no es significativa. No se han publicado resultados de MMLU, HumanEval u otros benchmarks estándar en la información disponible.

## Requisitos de hardware

- VRAM/RAM estimada: 20 GB de pico para Q3_K_XL con contexto de 16K (cabe en Mac de 32 GB) y 26 GB de pico para Q4_K_XL con contexto de 16K (recomendado en Mac de 48 GB), ambos con `--lazy-mode on` para dejar la tabla de n-gramas en SSD.
- `mmproj` de visión: añade aproximadamente 1 GB de memoria.
- GPU recomendadas: no disponibles en la publicación; la ejecución de ejemplo usa `-ngl 99` (todas las capas en GPU) y se probó en Apple Silicon. No se listan A100, H100 ni RTX 4090.
- En GPU de consumo: el archivo Q3_K_XL podría caber en GPU de 24 GB solo si el offload es parcial, extremo no verificado en la información; Q4_K_XL exige 26 GB de memoria pico, por encima de una RTX 4090 de 24 GB.
- Opciones de despliegue: `llama-server` y cualquier aplicación construida sobre llama.cpp (build b12974 o superior con soporte Qwen4). El perfil de `dsh` usa el endpoint compatible con OpenAI.
- Latencia y throughput: no disponibles. El autor solo reporta la cifra de memoria pico y los KL de calidad; no publica tokens por segundo.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento / datos | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| netprojects/Qwen4-35B-A3B-dsh-adapted-GGUF | 56,4B totales (A3B activos norminales) | Hasta 262.144 | KL 0,053 (Q4_K_XL); 48/50 GSM8K; reducción de tokens reportada por Harness Hub | Apache 2.0 | GGUF en HF (2 tamaños) |
| harness-hub/Qwen4-35B-A3B-dsh-adapted | Igual | Igual | Modelo sin cuantizar; base de los benchmarks anteriores | Apache 2.0 | Pesos originales en HF |
| netprojects/Qwen4-35B-A3B-GGUF | Qwen4-35B-A3B sin adaptador | Igual | Mismo `mmproj` de visión reutilizado | Apache 2.0 | GGUF en HF |
| unsloth/Qwen4-35B-A3B-GGUF | Qwen4-35B-A3B sin adaptador | Igual | Layout XL de Unsloth que replica este repositorio | Apache 2.0 | GGUF en HF |

No se dispone de comparativas con modelos de la misma categoría (MoE de ~35B con ~3B activos) ajenos a la familia Qwen4 en la información proporcionada.

## Limitaciones y advertencias

- Los benchmarks de dsh están medidos sobre el modelo sin cuantizar y no son extrapolables directamente a los GGUF; la cuantización introduce divergencia KL de 0,094 (Q3) y 0,053 (Q4) frente al BF16 fusionado.
- El adaptador pierde precisión frente al base en SWE-bench Pro en `low` (−7,3 puntos) y en Terminal-Bench 2.1 en `xhigh` (−6,1 puntos); el intervalo de confianza de la primera medida llega casi a cero, y en otras cuatro configuraciones la precisión es equivalente.
- El adaptador se entrenó con búsqueda y descarga web desactivadas, por lo que no cabe esperar mejor rendimiento en tareas que requieran estas herramientas.
- El modelo no ha sido validado en idiomas concretos: la model card no lista idiomas y la evaluación KL usa cinco idiomas sin nombrarlos.
- Los niveles de esfuerzo de razonamiento deben coincidir entre el servidor (`--chat-template-kwargs`) y el perfil de dsh (`reasoning`); una discrepancia puede alterar el comportamiento esperado.
- `supportsDeveloperRole: false` es necesario para que el prompt de sistema llegue como mensaje `system`, ya que la plantilla de chat de Qwen4 así lo espera; configurarlo de otro modo puede degradar el rendimiento del agente.
- La licencia Apache 2.0 permite uso comercial, pero debe conservarse el aviso de licencia y atribución según los términos del modelo base y del adaptador.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y se actualizó minutos después de su creación: no existen validaciones independientes de la comunidad.
- El tamaño del repo (70,6 GB) y la memoria requerida (20–26 GB con contexto de 16K) implican restricciones claras para entornos con poca memoria; el contexto de 262K no se probó en los archivos GGUF más allá de las pruebas de humo.

## Enlaces

- Repositorio HF: https://huggingface.co/netprojects/Qwen4-35B-A3B-dsh-adapted-GGUF
- Archivos: https://huggingface.co/netprojects/Qwen4-35B-A3B-dsh-adapted-GGUF/blob/main/Qwen4-35B-A3B-dsh-adapted-LayerFit-Q3_K_XL.gguf
- Archivos: https://huggingface.co/netprojects/Qwen4-35B-A3B-dsh-adapted-GGUF/blob/main/Qwen4-35B-A3B-dsh-adapted-Q4_K_XL.gguf
- Vision: https://huggingface.co/netprojects/Qwen4-35B-A3B-dsh-adapted-GGUF/blob/main/mmproj-Qwen4-35B-A3B-BF16.gguf
- Adaptador origen: https://huggingface.co/harness-hub/Qwen4-35B-A3B-dsh-adapted
- Adaptador (resultados): https://huggingface.co/harness-hub/Qwen4-35B-A3B-dsh-adapted#results
- Modelo base: https://huggingface.co/Qwen/Qwen4-35B-A3B
- GGUF sin adaptador de netprojects: https://huggingface.co/netprojects/Qwen4-35B-A3B-GGUF
- GGUF de Unsloth: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- DeepSeek Harness (npm): https://www.npmjs.com/package/@deepseek-ai/dsh
