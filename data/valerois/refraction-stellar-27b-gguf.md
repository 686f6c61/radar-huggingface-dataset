# Valerois/Refraction-Stellar-27B-GGUF

## Resumen

Refraction-Stellar-27B es un ajuste fino (fine-tune) del modelo Qwen/Qwen3.8-27B, publicado por el usuario Valerois en Hugging Face. Se distribuye en formato GGUF con cuantizacion mixta de precision y esta disenado para la generacion local de codigo orientado a diseno visual: sitios web, escenas interactivas en Three.js, animaciones en Canvas y scripts de Blender. La version preservada en este repositorio es la vista previa v1.2, mientras que la version actual es Stellar 1.5.

El modelo cuenta con 27.320.697.856 parametros (unos 27,3 mil millones) y declara una longitud de contexto de 262.144 tokens, aunque el autor advierte de que el contexto disponible depende de la GPU, el runtime y la precision de la cache. Incluye una cabeza de prediccion multi-token (MTP) para decodificacion especulativa y un proyector de vision opcional en F16 (885 MiB) que permite procesar imagenes y capturas de pantalla. La licencia es Apache 2.0 y los idiomas declarados son ingles y turco.

Su relevancia actual radica en que ofrece capacidades de generacion de interfaces y escenas 3D en un unico archivo GGUF de 11,59 GiB (cuantizacion IQ3_XXS), ejecutable en llama.cpp y LM Studio, con soporte de razonamiento activable y contexto largo. El propio autor reconoce que se trata de mediciones internas con posible solapamiento de entrenamiento, por lo que conviene tratarlo como un modelo experimental de vista previa.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (fine-tune de Qwen/Qwen3.8-27B) con cabeza de prediccion multi-token (MTP) |
| Parametros totales | 27.320.697.856 (27,3 B) |
| Parametros activos | No disponible (no se indica que sea MoE) |
| Longitud de contexto | 262.144 tokens declarados (el contexto efectivo depende de GPU, runtime, precision de cache y proyector) |
| Tipos de cuantizacion | GGUF con cuantizacion mixta: 128 tensores IQ3_XXS, 105 IQ3_S, 81 Q4_K, 48 Q5_K, 48 Q8_0 y 360 F32 (770 tensores en total) |
| Idiomas soportados | Ingles (en) y turco (tr) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (11,59 GiB el archivo principal IQ3_XXS; 885 MiB el proyector de vision F16) |

## Arquitectura y entrenamiento

Stellar 27B es un ajuste fino de Qwen3.8-27B con relacion `finetune` declarada. El archivo GGUF incluye la plantilla de chat y la cabeza de prediccion multi-token, lo que habilita decodificacion especulativa cuando el runtime la soporta. El modelo incorpora un modo de razonamiento (etiquetas think) que puede desactivarse con `--reasoning off` en llama.cpp, y un proyector de vision opcional para entrada de imagenes.

El entrenamiento de la version v1.2 proceso 102.585.055 tokens y se selecciono el paso 1.980 segun la perdida de validacion. Los datasets declarados en la model card cubren diseno web, razonamiento, codigo y escenas 3D: ccore/CCORE-Web-Designs, Tesslate/UIGEN-T2, Tesslate/UIGEN-T3-Dataset-Extended-Reasoning, ShubhamRasal/halo-blender-bpy-sft, gamansai/Alpha-WebDesign-Pro-60h, nvidia/OpenCodeReasoning, open-thoughts/OpenThoughts3-1.2M, barandinho/turkish-reasoning-distilled-sft, angrygiraffe/claude-opus-4.6-4.7-reasoning-8.7k, glyphsoftware/opus-4.6-frontend-development, ccore/ThreeJS-3D-Scenes-v2, liumindmind/Fable-Kawaii-3D-ThreeJS y r0b0tlab/qwen3.8-max-glm5.2-kimi-k3-distillation. La model card no detalla la composicion exacta ni si se aplicaron tecnicas de RLHF o DPO, por lo que esos datos se consideran no disponibles.

## Capacidades

- Generacion de codigo para sitios web (HTML, CSS y JavaScript) a partir de briefs cortos en los que el modelo decide las decisiones visuales.
- Creacion de escenas 3D interactivas con Three.js y animaciones en Canvas.
- Generacion de scripts de Blender (bpy), segun el dataset de ajuste declarado.
- Razonamiento activable mediante etiquetas think, desactivable para generacion directa.
- Entrada de imagenes y capturas de pantalla mediante el proyector de vision opcional en F16.
- Decodificacion especulativa mediante la cabeza de prediccion multi-token (MTP) incluida en el GGUF.
- Soporte de contexto largo (262.144 tokens declarados).
- Capacidades multilingues limitadas a ingles y turco.
- La model card menciona posibles llamadas repetidas a herramientas, lo que sugiere soporte de tool calling, aunque no se documenta de forma explicita.

## Casos de uso

- Prototipado rapido de sitios web: a partir de un brief corto en ingles, el modelo genera HTML completo con diseno visual, como demuestran los ejemplos de la galeria (estudio de ceramica, pagina de producto de cafe). Es adecuado porque fue ajustado especificamente sobre datasets de diseno web y frontend.
- Escenas 3D interactivas en navegador: el modelo genera codigo Three.js para escenas como un orrery del sistema solar, aprovechando los datasets de escenas 3D y el contexto largo para mantener coherencia en archivos extensos.
- Animaciones en Canvas: puede producir animaciones como una noche lluviosa sobre una ciudad, con el modo de razonamiento desactivado para respuestas mas directas.
- Automatizacion de Blender: genera scripts bpy para escenas 3D, util en pipelines de contenido procedural donde se necesita codigo reproducible.
- Asistente de desarrollo frontend en local: integrado en LM Studio o llama.cpp con 32K de contexto, Flash Attention y cache Q4_0, sirve para iterar sobre interfaces sin depender de la nube.
- Analisis de capturas de pantalla: con el proyector de vision F16, el modelo puede leer imagenes y capturas para generar o corregir codigo de interfaz a partir de una referencia visual.
- Generacion de codigo con razonamiento en pipelines de CI/CD: el modo de razonamiento activado permite resolver tareas de programacion mas complejas, aunque el autor recomienda politicas de parada a nivel de aplicacion para trabajos desatendidos.

## Benchmarks y rendimiento

| Evaluacion | Resultado | Condiciones |
|---|---:|---|
| HumanEval | 132 / 164 | Plantilla de chat nativa, decodificacion greedy, 1.280 tokens de salida incluyendo razonamiento |
| HumanEval | 148 / 164 | Completado directo con bloque think cerrado, KV en Q4_0, mismo presupuesto de salida |
| VCBench v1 | 57,2 / 100 | 48 tareas, puntuacion automatica, sin juez visual, 20 pasos, 16.384 tokens por turno |
| Prompts visuales cortos | 19 / 20 renderizados | Razonamiento desactivado, 15.360 tokens de salida, sin prompt de Studio |

Desglose de VCBench: 37,5 en diseno, 25,0 en Blender y 87,5 en video; cinco tareas con errores de API se mantuvieron en la puntuacion. Las dos ejecuciones de HumanEval usaron formatos de peticion y configuraciones de cache distintas; en la primera, 28 respuestas fallidas agotaron el presupuesto de tokens. El autor advierte de que son mediciones internas y de que puede existir solapamiento con los datos de entrenamiento.

## Requisitos de hardware

- VRAM estimada: el archivo principal IQ3_XXS ocupa 11,59 GiB, por lo que se necesita al menos 12-16 GB de VRAM para cargarlo completo con cache reducida; el proyector de vision anade 885 MiB.
- GPU recomendadas: el autor menciona un caso de 16 GB de VRAM sin verificar 128K de contexto en esa configuracion; para contexto largo real se recomiendan GPUs de 24 GB o superiores (RTX 4090, A100, H100).
- Cabe en GPU de consumo: si, en tarjetas de 16 GB o mas con cuantizacion IQ3_XXS y cache KV en Q4_0.
- Opciones de despliegue: llama.cpp (`llama-server`), LM Studio, y cualquier runtime compatible con GGUF y decodificacion especulativa MTP.
- Configuracion recomendada por el autor: contexto inicial de 32K, Flash Attention activada y cache Q4_0 para K y V; comando de ejemplo: `llama-server -m Stellar-27B-v1.2-IQ3_XXS.gguf -ngl 99 -fa on -ctk q4_0 -ctv q4_0 -c 32768 -np 1 --reasoning off`.
- Latencia y throughput: no disponibles; el autor no publica cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia |
|---|---:|---:|---|---|
| Refraction-Stellar-27B (v1.2) | 27,3 B | 262.144 declarados | Codigo, diseno web, Three.js, Blender, vision opcional | Apache 2.0 |
| Qwen/Qwen3.8-27B (base) | ~27 B | No disponible en esta ficha | Modelo generalista de texto | No disponible en esta ficha |
| Stellar 1.5 (Valerois) | No disponible | No disponible | Version actual del mismo linaje | Apache 2.0 |

La comparativa con alternativas de terceros no esta disponible en la informacion proporcionada. El autor recomienda usar Stellar 1.5 como version actual frente a esta vista previa v1.2.

## Limitaciones y advertencias

- Es una vista previa v1.2; el autor recomienda migrar a Stellar 1.5 para la version actual.
- El modelo puede identificarse como Qwen en conversacion.
- Riesgo de alucinacion en codigo y assets: algunos resultados de la galeria dependen de recursos no disponibles, y algunas escenas 3D tienen encuadre o iluminacion deficientes.
- El contexto de 262.144 tokens es declarado, pero no se ha verificado 128K en una GPU de 16 GB; el contexto efectivo depende de GPU, runtime, precision de cache y proyector.
- Algunos prompts pueden provocar generaciones largas o llamadas repetidas a herramientas; se recomienda una politica de parada a nivel de aplicacion para trabajos desatendidos.
- Los benchmarks son mediciones internas con posible solapamiento de entrenamiento; no deben tomarse como comparacion independiente.
- Idiomas limitados a ingles y turco; no se declara soporte de otros idiomas, incluido el espanol.
- La licencia Apache 2.0 permite uso comercial, pero conviene revisar las obligaciones de atribucion y las condiciones del modelo base Qwen3.8-27B.
- La cabeza MTP y la decodificacion especulativa dependen del soporte y la configuracion del runtime.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/Valerois/Refraction-Stellar-27B-GGUF
- Version actual Stellar 1.5: https://huggingface.co/Valerois/Stellar-27B
- Repositorio de la vista previa v1.2: https://huggingface.co/Valerois/Refraction-Stellar-27B-GGUF-Preview
- Modelo base: https://huggingface.co/Qwen/Qwen3.8-27B
- Dataset VCBench: https://huggingface.co/datasets/Valerois/vcbench/tree/1a07ed8756051876ccb7629a50665a1578fec818
- Perfil del autor: https://huggingface.co/Valerois
