# Valerois/Refraction-Stellar-27B-GGUF-Preview

## Resumen

Stellar 27B Preview (v1.2) es un ajuste fino de Qwen/Qwen3.8-27B desarrollado por Valerois, orientado a generacion de codigo para diseno web, escenas 3D interactivas y animaciones. Se distribuye exclusivamente en formato GGUF cuantizado en precision mixta (11,59 GiB), con soporte nativo de llama.cpp y LM Studio, y una cabeza de prediccion multi-token (MTP) incluida para decodificacion especulativa. La arquitectura subyacente es la del modelo base Qwen3.8-27B, con 27.320.697.856 parametros (27,3B) y una ventana de contexto declarada de 262.144 tokens.

El modelo resuelve un nicho concreto: convertir briefs breves en lenguaje natural en HTML, CSS, JavaScript, escenas Three.js y scripts de Blender con decisiones visuales autonomamente resueltas por el modelo. Incluye un proyector de vision opcional (mmproj F16, 885 MiB) para entrada de imagenes y capturas de pantalla. La licencia Apache 2.0 y el peso reducido de la cuantizacion IQ3_XXS lo hacen relevante para despliegue local en GPU de consumo, aunque el autor advierte que la verificacion de contexto largo en 16 GB de VRAM no se ha realizado para esta version.

Esta ficha documenta la version preview v1.2, preservada en el repositorio; el autor remite a Stellar 1.5 como version actual.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen/Qwen3.8-27B), con cabeza MTP para decodificacion especulativa |
| Parametros totales | 27.320.697.856 (27,3B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens declarados; el contexto efectivo depende de GPU, runtime, precision de cache y proyector |
| Tipos de cuantizacion | GGUF en precision mixta: 128 tensores IQ3_XXS, 105 IQ3_S, 81 Q4_K, 48 Q5_K, 48 Q8_0 y 360 F32 (770 tensores en total). Cache KV configurable (Q4_0 recomendado) |
| Idiomas soportados | Ingles (en) y turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp, LM Studio); proyector de vision GGUF F16 |
| Tamano del repo | 38,3 GB |
| Tamano del archivo principal | 11,59 GiB (IQ3_XXS) |
| Proyector de vision | 885 MiB (mmproj-Stellar-27B-F16.gguf) |
| Modelo base | Qwen/Qwen3.8-27B (finetune) |

## Arquitectura y entrenamiento

Stellar 27B es un fine-tune del modelo Qwen3.8-27B. La model card no detalla la arquitectura interna del modelo base mas alla de su naturaleza transformer, pero si documenta que la distribucion GGUF incluye la cabeza de prediccion multi-token (MTP), que habilita decodificacion especulativa cuando el runtime la soporta. La cuantizacion es mixta: la mayor parte de los tensores estan en IQ3_XXS e IQ3_S, con una fraccion en Q4_K, Q5_K y Q8_0, y 360 tensores mantenidos en F32, lo que sugiere que las capas mas sensibles se preservan en mayor precision.

El entrenamiento de la version v1.2 proceso 102.585.055 tokens y el checkpoint seleccionado fue el paso 1.980, elegido por perdida de validacion. El dataset combina fuentes de diseno web y UI (ccore/CCORE-Web-Designs, Tesslate/UIGEN-T2, Tesslate/UIGEN-T3-Dataset-Extended-Reasoning, gamansai/Alpha-WebDesign-Pro-60h, glyphsoftware/opus-4.6-frontend-development), escenas 3D y Three.js (ccore/ThreeJS-3D-Scenes-v2, liumindmind/Fable-Kawaii-3D-ThreeJS), scripting de Blender (ShubhamRasal/halo-blender-bpy-sft), razonamiento de codigo (nvidia/OpenCodeReasoning, open-thoughts/OpenThoughts3-1.2M), razonamiento en turco (barandinho/turkish-reasoning-distilled-sft), trazas de razonamiento (angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k) y destilacion de modelos (r0b0tlab/qwen3.8-max-glm5.2-kimi-k3-distillation). No se especifica si hubo RLHF o DPO.

## Capacidades

- Generacion de codigo para sitios web: HTML, CSS y JavaScript a partir de briefs breves en lenguaje natural.
- Escenas 3D interactivas con Three.js y animaciones sobre Canvas.
- Scripting de Blender (bpy) para generacion de escenas y objetos 3D.
- Modo de razonamiento activable o desactivable mediante la opcion `--reasoning` de llama.cpp (etiquetas think en la plantilla de chat); el autor recomienda desactivarlo para prototipado visual rapido.
- Entrada de imagenes y capturas de pantalla mediante el proyector de vision opcional (mmproj F16).
- Decodificacion especulativa mediante la cabeza MTP incluida en el GGUF.
- Soporte multilingue limitado a ingles y turco.
- Conversacion multi-turno con plantilla de chat integrada en el archivo GGUF.
- Compatibilidad con tool calling: el autor advierte de que algunas peticiones pueden provocar llamadas repetidas a herramientas, por lo que recomienda politicas de parada a nivel de aplicacion.
- Contexto largo declarado de hasta 262.144 tokens (no verificado a 128K en GPU de 16 GB).

## Casos de uso

- Prototipado rapido de sitios web: a partir de un brief de una frase ("Design a ceramics studio website in English"), el modelo genera HTML completo con maquetacion y composicion visual resueltas. Adecuado para explorar variantes de diseno sin escribir especificaciones detalladas.
- Generacion de escenas 3D con Three.js: el modelo produce escenas interactivas (por ejemplo, un orrery de museo espacial) integrables en paginas web. La ventana de contexto de 262K tokens permite incluir librerias y codigo existente como referencia.
- Animaciones sobre Canvas: generacion de efectos visuales (lluvia nocturna, paisajes urbanos) directamente en codigo ejecutable en navegador.
- Scripting de Blender automatizado: generacion de scripts bpy para construir escenas y objetos 3D, util en pipelines de contenido procedural.
- Revision de interfaces a partir de capturas: con el proyector de vision, el modelo puede recibir una captura de pantalla y generar codigo que reproduzca o modifique la interfaz.
- Asistencia de codigo frontend en local: integrable en LM Studio o llama.cpp para autocompletado y generacion de componentes en entornos sin acceso a APIs en la nube, con licencia Apache 2.0 apta para uso comercial.
- Generacion de paginas de producto (por ejemplo, una pagina de cafe) con imagenes y textos coherentes, util para equipos de marketing que necesitan maquetas rapidas.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Condiciones |
|---|---:|---|
| HumanEval | 132 / 164 | Plantilla de chat nativa, decodificacion greedy, 1.280 tokens de salida incluyendo razonamiento |
| HumanEval | 148 / 164 | Completado en bruto con bloque de razonamiento cerrado, cache KV Q4_0, mismo presupuesto de salida |
| VCBench v1 | 57,2 / 100 | 48 tareas, puntuacion automatica, sin juez visual, 20 pasos, 16.384 tokens por turno |
| Prompts visuales cortos | 19 / 20 renderizados | Razonamiento desactivado, 15.360 tokens de salida, sin prompt de Studio |

Desglose de VCBench v1: 37,5 en diseno, 25,0 en Blender y 87,5 en video. Cinco tareas sufrieron errores de API y se mantuvieron en la puntuacion. En la primera ejecucion de HumanEval, 28 respuestas fallidas agotaron el presupuesto de tokens. El autor indica que son mediciones internas y que puede haber solapamiento con datos de entrenamiento. Una ejecucion exploratoria adicional con cambios de configuracion a mitad de prueba fue excluida de la tabla.

## Requisitos de hardware

- VRAM estimada para inferencia: el archivo principal IQ3_XXS ocupa 11,59 GiB; con cache KV en Q4_0 y contexto de 32K, el consumo total cabe en GPU de 16 GB segun la configuracion recomendada por el autor, aunque no se ha verificado contexto de 128K en 16 GB para esta version.
- Proyector de vision: 885 MiB adicionales si se usa entrada de imagenes.
- GPU recomendadas: no se especifican modelos concretos; la cuantizacion IQ3_XXS esta pensada para GPU de consumo de 16 GB o superiores. En GPU de datacenter (A100, H100) el modelo cabe holgadamente y permite contextos mucho mayores.
- Despliegue: llama.cpp (llama-server) y LM Studio son los runtimes documentados. Configuracion recomendada por el autor: `-ngl 99 -fa on -ctk q4_0 -ctv q4_0 -c 32768 -np 1 --reasoning off`.
- Latencia y throughput: no disponible. El autor no publica cifras de tokens por segundo.
- Contexto practico: el modelo declara 262.144 tokens, pero el contexto disponible depende de GPU, runtime, precision de cache y proyector.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Stellar 27B Preview v1.2 | 27,3B | 262.144 tokens (declarado) | Apache 2.0 | GGUF | Fine-tune de Qwen3.8-27B, especializado en codigo web, Three.js y Blender |
| Qwen/Qwen3.8-27B (base) | 27,3B | No disponible | No disponible en la informacion proporcionada | No disponible | Modelo base del que deriva Stellar; capacidades generalistas |
| Stellar 1.5 (Valerois) | No disponible | No disponible | No disponible | No disponible | Version actual del mismo autor, referenciada como sustituta del preview |

No se dispone de datos de benchmarks de los modelos comparables en la informacion proporcionada, por lo que no es posible establecer comparaciones cuantitativas de rendimiento.

## Limitaciones y advertencias

- El modelo puede identificarse como Qwen en conversacion, lo que puede confundir en despliegues de cara al usuario.
- Riesgo de generaciones largas o llamadas repetidas a herramientas en algunos prompts; el autor recomienda politicas de parada a nivel de aplicacion para trabajo no supervisado.
- Algunas salidas de la galeria de ejemplos dependen de recursos no disponibles y algunas escenas 3D presentan encuadre o iluminacion deficientes.
- Los benchmarks son mediciones internas con posible solapamiento con datos de entrenamiento; no son comparables directamente con evaluaciones externas.
- Soporte de idiomas limitado a ingles y turco; el rendimiento en castellano no esta documentado.
- La verificacion de contexto largo (128K) en GPU de 16 GB no se ha realizado para esta version.
- Es una version preview preservada; el autor recomienda migrar a Stellar 1.5 para la version actual.
- La licencia Apache 2.0 permite uso comercial, pero deben respetarse las condiciones de las licencias del modelo base Qwen3.8-27B y de los datasets de entrenamiento, cuyas condiciones no se detallan en la informacion disponible.
- Riesgo de alucinacion en codigo generado: los ejemplos visuales muestran composicion y maquetacion, pero no miden interactividad ni correccion funcional.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Valerois/Refraction-Stellar-27B-GGUF-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Version actual Stellar 1.5: https://huggingface.co/Valerois/Stellar-27B
- Perfil del autor: https://huggingface.co/Valerois
- Descarga del modelo principal IQ3_XXS: https://huggingface.co/Valerois/Refraction-Stellar-27B-GGUF-Preview/resolve/main/Stellar-27B-v1.2-IQ3_XXS.gguf
- Descarga del proyector de vision: https://huggingface.co/Valerois/Refraction-Stellar-27B-GGUF-Preview/resolve/main/mmproj-Stellar-27B-F16.gguf
- Dataset VCBench: https://huggingface.co/datasets/Valerois/vcbench
- Version v1.1: https://huggingface.co/Valerois/Refraction-Stellar-27B-GGUF-Preview/tree/v1.1
