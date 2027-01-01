# Thox-ai/ThoxWork-Analyst-8B

## Resumen

ThoxWork-Analyst-8B es un modelo de generacion de texto de 8.000 millones de parametros publicado por Thox-ai sobre los pesos de Qwen/Qwen3-8B. El autor declara explicitamente que no ha entrenado los pesos: se trata de un empaquetado ("configuration-derived") que combina el modelo base con un system prompt de perfil empresarial, un Modelfile de Ollama y un paquete de conocimiento versionado (Knowledge Pack) orientado a sitios de "MeshGroup". Los pesos son identicos a los de Thox-ai/thoxmeshgroup-federated-8b (mismo SHA256 de fichero).

El objetivo declarado es el despliegue local-first y on-device en dispositivos THOX (ThoxMini y ThoxClip, ambos con SoC Allwinner A733 y 12 GB de RAM), con contextos de 8.192 tokens y cuantizacion Q4_K_M de 5,23 GB. Por su origen, la relevancia practica del listado esta en la configuracion y la evaluacion publicada (GSM8K 89,3%, MATH 73,3%, ARC-Challenge 92,7%, 100% de llamadas nativas a herramientas), no en una mejora de los pesos respecto al modelo base.

Los datos de evaluacion publicados son limitados: no hay columna de comparacion con el modelo base ("not measured"), las pruebas son conjuntos de 150 items y no se han publicado resultados de benchmarks estandar como MMLU o HumanEval.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer derivado de Qwen3-8B (no se detalla en la model card; se hereda del modelo base) |
| Parametros totales | 8B |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | 8.192 tokens (configuracion de despliegue en dispositivos THOX; no se especifica la ventana nativa del modelo base) |
| Tipos de cuantizacion | Q4_K_M (unico publicado, 5,23 GB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache-2.0 (heredada del modelo base; conservar el aviso Apache) |
| Formato de pesos | Ollama Modelfile (GGUF, para llama.cpp/Ollama) |

## Arquitectura y entrenamiento

ThoxWork-Analyst-8B no es un modelo entrenado por Thox-ai: la model card indica de forma explicita que los pesos proceden de Qwen/Qwen3-8B, que Thox no realizo entrenamiento alguno y que el repositorio contiene unicamente el empaquetado (Modelfile, manifest, Knowledge Pack y documentacion). Cualquier caracteristica arquitectonica relevante (atencion, plantilla de chat, modo de razonamiento de Qwen3) se hereda del modelo base y no se describe en detalle en la informacion disponible.

La diferenciacion del listado es de configuracion: un system prompt de perfil empresarial del THOX Work MeshGroup Model Kit, un Knowledge Pack versionado y ajustes de ejecucion. Ademas, el listado comparte pesos con Thox-ai/thoxmeshgroup-federated-8b y ambos sirven el mismo fichero (SHA256 `a3de86cd1c132c822487ededd47a324c50491393e6565cd14bafa40d0b8e686f`). No hay informacion sobre datos de entrenamiento, RLHF, DPO ni innovaciones tecnicas propias.

## Capacidades

- Generacion de texto en ingles orientada a tareas de analisis y trabajo empresarial.
- Razonamiento aritmetico y matematico de varios pasos dentro del modo de razonamiento activado (la evaluacion usa "thinking on" y la model card menciona etiquetas think).
- Resolucion de cuestiones de conocimiento general y cientifico a nivel de ARC-Challenge.
- Llamada a herramientas (tool calling / function calling): 100% de llamadas nativas realizadas en 146 prompts reservados y 100% de abstenicion cuando ninguna herramienta aplica.
- Seleccion de argumentos de herramienta: 52,7% de coincidencia exacta, lo que indica que invoca funciones fiablemente pero no siempre con parametros exactos.
- Despliegue local-first on-device mediante Ollama y llama.cpp.
- Capacidades multilingues: no disponibles fuera del ingles (el campo `language` solo declara `en`).
- No se documentan capacidades de vision, audio ni agentes multi-paso autonomas.

## Casos de uso

- Asistente de analisis en intranet empresarial: uso en sitios "MeshGroup" con dominios de seguridad aislados y solicitudes entre sitios mediante concesiones de politica y transporte autenticado, sin salida a servicios en la nube.
- Ejecucion en dispositivos de borde: inferencia en ThoxMini y ThoxClip (Allwinner A733, 12 GB de RAM) con Q4_K_M y 8.192 tokens de contexto, donde el pico medido es de 6.781 MB.
- Automatizacion de calculos administrativos: el 89,3% en GSM8K y el 73,3% en MATH niveles 1-4 lo hacen adecuado para estimaciones numericas con verificacion posterior.
- Catalogos de funciones en herramientas internas: el 100% de llamadas nativas permite integrarlo en orquestadores que esperan invocaciones de funcion, con validacion de argumentos en el cliente dado el 52,7% de coincidencia exacta.
- Base para prototipos y pruebas de integracion: al ser un empaquetado reproducible con SHA256 publicado, sirve como artefacto fijo (5.225.374.496 bytes) para pipelines de CI y despliegue versionado en Ollama.
- Consulta sobre documentacion interna: el Knowledge Pack versionado del fabricante se emplea como capa de contexto; la model card reporta un grounding de 8/8 en la evaluacion del 2026-11-01.

## Benchmarks y rendimiento

Evaluacion estandar THOX (150 items por conjunto, `ollama 0.40.17`, thinking activado, semilla por item, system prompt plano). Resultados publicados el 2026-12-03:

| Prueba | Base Qwen3-8B | ThoxWork-Analyst-8B |
|---|---|---|
| GSM8K (accuracy) | no medido | 89,3% |
| MATH niveles 1-4 (accuracy) | no medido | 73,3% |
| ARC-Challenge (accuracy) | no medido | 92,7% |
| Llamadas a herramienta: llamada nativa realizada | no medido | 100,0% |
| Llamadas a herramienta: coincidencia exacta | no medido | 52,7% |
| Sin llamada cuando ninguna herramienta aplica | no medido | 100,0% |
| GSM8K: mediana de tokens de respuesta | no medido | 1.032 |
| MATH: mediana de tokens de respuesta | no medido | 1.826 |
| ARC: mediana de tokens de respuesta | no medido | 525 |

El autor advierte que el margen es de ±4 puntos a 150 items y ±7 a 50, por lo que diferencias pequenas deben considerarse empates. No hay datos de MMLU, HumanEval ni comparaciones con otros modelos.

## Requisitos de hardware

- VRAM/RAM para Q4_K_M (5,23 GB de fichero): pico medido de 6.781 MB de RAM en Allwinner A733 con 12 GB.
- Perfil de referencia declarado: "6,68 GB footprint" en la seccion heredada de la model card.
- GPU recomendadas: no disponibles; el fabricante documenta CPU ARM (Allwinner A733) y no publica recomendaciones de GPU.
- Cabe en GPU de consumo: no confirmado por datos publicados; con 5,23 GB de pesos Q4_K_M es compatible con GPUs de 8 GB o mas en llama.cpp u Ollama, pero no hay mediciones del autor al respecto.
- Opciones de despliegue: Ollama (`ollama run Thox-ai/thoxwork-analyst-8b`) y llama.cpp, ambos en los tags del modelo; vLLM y TGI no estan documentados.
- Rendimiento: 8,73 tok/s en generacion larga medida el 2026-11-01 sobre CPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento publicado | Licencia | Formato |
|---|---|---|---|---|---|
| ThoxWork-Analyst-8B | 8B | 8.192 (despliegue THOX) | GSM8K 89,3%; MATH L1-4 73,3%; ARC-C 92,7% | Apache-2.0 | GGUF / Ollama |
| Qwen/Qwen3-8B (modelo base) | 8B | no disponible en la informacion | no medido en la evaluacion THOX | Apache-2.0 | safetensors |
| Thox-ai/thoxmeshgroup-federated-8b | 8B | 8.192 (despliegue THOX) | mismos pesos y cifras (SHA256 compartido) | Apache-2.0 | GGUF / Ollama |

No se dispone de comparativas con otros modelos de 8B en la informacion proporcionada.

## Limitaciones y advertencias

- No existe evidencia de mejora sobre Qwen/Qwen3-8B: la columna del modelo base figura como "not measured" en todas las pruebas.
- Las mediciones provienen de un unico ejecucion (2026-12-03) en un PC, con 150 items por conjunto y margen de ±4 puntos.
- Solo idioma ingles declarado; no hay datos sobre comportamiento en castellano ni en otros idiomas.
- Tool calling: aunque invoca funciones el 100% de las veces, la coincidencia exacta de argumentos es del 52,7%, lo que exige validacion de esquema en el cliente.
- Riesgo de alucinacion no cuantificado; no se publican tasas de error ni estudios de sesgo.
- El repositorio es "packaging only": algunos apartados de la model card proceden de una version anterior del documento y no se volvieron a medir, segun reconoce el propio autor.
- Licencia Apache-2.0 heredada del modelo base: obliga a conservar el aviso Apache; los elementos propios de THOX (system profile, knowledge pack, empaquetado) quedan cubiertos por la misma licencia segun la card.
- Uso en entornos multi-sitio: el fabricante exige concesiones explicitas de politica y transporte autenticado para peticiones entre sitios.
- La ventana de contexto de 8.192 tokens corresponde a la configuracion de despliegue documentada, no necesariamente al maximo nativo del modelo base.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/Thox-ai/ThoxWork-Analyst-8B
- Modelo en Ollama: https://ollama.com/Thox-ai/thoxwork-analyst-8b
- Modelo relacionado (mismos pesos): https://ollama.com/Thox-ai/thoxmeshgroup-federated-8b
- Modelo base: https://huggingface.co/Qwen/Qwen3-8B
