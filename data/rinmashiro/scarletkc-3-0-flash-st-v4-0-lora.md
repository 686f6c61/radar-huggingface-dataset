# RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0-LoRA

## Resumen

ScarletKc-3.0-Flash-ST-v4.0-LoRA es un adaptador PEFT LoRA de rango 16 publicado por RINMASHIRO sobre el checkpoint base ScarletKc/ScarletKc-3.0-Flash, una arquitectura de tipo Qwen4 MoE (etiquetada como qwen4_moe) orientada a generacion de texto e imagen-texto. El adaptador ocupa aproximadamente 0,1 GB en el repositorio y contiene unos 16,22 millones de parametros entrenables, lo que representa el 0,0290 % del total de pesos del modelo base.

Su proposito es especializar el modelo base en escritura creativa y roleplay de estilo novelesco en chino, con soporte adicional para ingles y japones, mediante un ajuste fino con DPO sobre datos de conversacion de SillyTavern y corpus estructurados de contenido para adultos. El adaptador esta estrictamente vinculado a una revision concreta del modelo base (285da6f2bc911611fe8e7c8340108943a0381420), por lo que no es intercambiable con otras versiones del checkpoint.

Es relevante porque demuestra un patron de publicacion limpio y reproducible: adaptador LoRA separado, modelo fusionado en BF16 y cuantizaciones GGUF con imatrix, con enlaces cruzados entre los tres repositorios y una licencia Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador PEFT LoRA sobre modelo base de tipo Qwen4 MoE con capas de atencion completa, Gated DeltaNet (atencion lineal) y expertos MoE compartidos |
| Parametros totales | 16,22 M de parametros entrenables en el adaptador (0,0290 % del modelo base); el total del modelo base no se detalla en la informacion disponible |
| Parametros activos | No disponible (el nombre del repositorio sugiere un modelo base de 35B-A3B, pero no se confirma en la model card del adaptador) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | GGUF con imatrix, publicado en repositorio separado (RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF); el adaptador se distribuye en safetensors |
| Idiomas soportados | Chino (zh), ingles (en), japones (ja) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (PEFT LoRA); el modelo fusionado se publica en BF16 |

## Arquitectura y entrenamiento

El adaptador se aplica sobre 220 matrices del modelo base, sin tocar los expertos enrutados del MoE, las tablas de consulta PLE, el codificador visual ni la cabeza MTP. Los modulos objetivo son las proyecciones de atencion completa (q_proj, k_proj, v_proj, o_proj), las proyecciones de la atencion lineal Gated DeltaNet (in_proj_qkv, out_proj) y las proyecciones del experto compartido del MoE (mlp.shared_expert.gate_proj, up_proj, down_proj). La configuracion LoRA es r=16, lora_alpha=32 y lora_dropout=0.0.

El entrenamiento es un ajuste fino con DPO sobre un conjunto de datos construido por el autor a partir de conversaciones de SillyTavern de calidad seleccionada (destiladas de un modelo profesor) y corpus de contenido para adultos con acciones, trama y dialogo estructurados. No se detallan el numero de tokens de entrenamiento, la composicion exacta del dataset ni hiperparametros de optimizacion. La model card remite al repositorio principal para el linaje completo y los resultados de evaluacion.

## Capacidades

- Generacion de texto en chino, ingles y japones, con enfasis en prosa novelesca y roleplay.
- Escritura creativa de largo alcance en conversaciones multi-turno orientadas a personajes.
- Capacidad de entrada imagen-texto heredada del pipeline image-text-to-text del modelo base.
- Ajuste especifico para roleplay en SillyTavern, con presets de muestreo recomendados en el repositorio principal.
- Contenido para adultos (18+) en contexto de ficcion voluntaria.
- No se documenta soporte explicito de tool calling, function calling ni razonamiento multi-paso en la informacion disponible.

## Casos de uso

- Roleplay conversacional en SillyTavern: el adaptador esta entrenado especificamente para este entorno, con presets de muestreo documentados en el repositorio principal, lo que permite mantener personajes coherentes en sesiones largas.
- Escritura creativa asistida en chino: generacion de escenas, dialogos y continuaciones narrativas con estilo novelesco, aprovechando el ajuste DPO sobre conversaciones de calidad seleccionada.
- Generacion de ficcion interactiva multilingue: el soporte de zh, en y ja permite construir experiencias narrativas con personajes que cambian de idioma segun el contexto.
- Prototipado de personajes para juegos de texto: el adaptador puede cargarse sobre el modelo base para experimentar con voces y estilos de personaje sin reentrenar el modelo completo.
- Investigacion sobre ajuste fino eficiente: con solo 16,22 M de parametros entrenables y 0,0290 % del total, sirve como caso de estudio reproducible de LoRA sobre arquitecturas MoE hibridas con atencion lineal.
- Despliegue ligero con GGUF: el repositorio de cuantizaciones imatrix permite ejecutar el modelo fusionado en entornos con recursos limitados, manteniendo el comportamiento del adaptador.
- Evaluacion comparativa de tecnicas de alineacion: el uso de DPO sobre datos de roleplay permite estudiar el efecto de la alineacion en dominios creativos y de ficcion.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para el adaptador aislado; depende del modelo base. El adaptador ocupa unos 65 MB en precision de entrenamiento y el repositorio completo 0,1 GB.
- GPU recomendadas: no disponible en la informacion proporcionada; el modelo base, segun el nombre del repositorio, seria de 35B-A3B, lo que sugiere necesidad de GPU de datacenter o consumer de gama alta con cuantizacion.
- Cabe en consumer GPU: no confirmado; las cuantizaciones GGUF del repositorio separado permiten reducir requisitos, pero no se detallan tamanos concretos.
- Opciones de despliegue: transformers + peft para el adaptador; llama.cpp u otros runners GGUF para las cuantizaciones del repositorio fusionado. No se mencionan vLLM, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ScarletKc-3.0-Flash-ST-v4.0-LoRA | 16,22 M entrenables (adaptador) | No disponible | No disponible | Apache 2.0 | Hugging Face, 29 descargas |
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0 (fusionado) | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF | No disponible | No disponible | No disponible | Apache 2.0 | Hugging Face |
| ScarletKc/ScarletKc-3.0-Flash (base) | No disponible | No disponible | No disponible | No disponible | Hugging Face |

No se dispone de datos de benchmarks ni de modelos comparables de terceros en la informacion proporcionada.

## Limitaciones y advertencias

- Contenido para adultos: el adaptador esta entrenado con corpus 18+ y la model card advierte de que debe usarse de forma legal y responsable.
- Vinculacion estricta a revision: el adaptador solo es valido sobre la revision 285da6f2bc911611fe8e7c8340108943a0381420 del modelo base; cargarlo sobre otra revision puede degradar el comportamiento.
- Sesgos conocidos: no documentados en la informacion disponible.
- Riesgo de alucinacion: no evaluado en la informacion disponible; al ser un ajuste DPO sobre datos de roleplay, el riesgo en tareas factuales no esta medido.
- Limitaciones de idioma: solo se declaran zh, en y ja; el rendimiento en castellano no esta documentado.
- Restricciones de licencia: Apache 2.0 permite uso comercial, pero el contenido generado debe cumplir la normativa aplicable sobre material para adultos.
- Caveat de produccion: el adaptador no toca los expertos enrutados del MoE, por lo que su efecto se limita a las proyecciones de atencion y al experto compartido; el comportamiento fuera del dominio de roleplay puede diferir del modelo base.
- Repositorio con muy poca traccion (29 descargas, 0 likes en el momento de la consulta), lo que limita la validacion comunitaria.

## Enlaces

- Adaptador LoRA: https://huggingface.co/RINMASHIRO/ScarletKc-3.0-Flash-ST-v4.0-LoRA
- Modelo fusionado BF16: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0
- Cuantizaciones GGUF: https://huggingface.co/RINMASHIRO/RINMASHIRO-ST-QWEN-4-35B-A3B-v1.0-GGUF
- Modelo base: https://huggingface.co/ScarletKc/ScarletKc-3.0-Flash
