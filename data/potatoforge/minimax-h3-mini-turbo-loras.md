# PotatoForge/minimax-h3-mini-turbo-loras

## Resumen

PotatoForge/minimax-h3-mini-turbo-loras es un paquete de tres LoRAs (adaptadores de bajo rango) compactos para el modelo base MiniMax-H3 (FL2VA), orientados a generación de vídeo y audio en pocos pasos ("turbo", 4 pasos). No es un modelo independiente: es un adaptador que debe cargarse sobre MiniMax-H3 con el flujo de trabajo habitual de ComfyUI. Su autor, PotatoForge, los publica como versiones reducidas de tres LoRAs turbo 4-step ya existentes (lightx2v, silveroxides y larryvrh), manteniendo entre el 96,2 % y el 97,5 % de la actualización de pesos original.

El problema que resuelve es el de espacio y transporte: reduce LoRAs de entre 0,78 GB y 1,96 GB a ficheros de 15 MB y 79 MB, sin cambio apreciable en el resultado visual en las pruebas realizadas (mismo prompt, misma semilla, 768x1344, W4A8 pruned H3, GTX 1660 Super de 6 GB). El ahorro es de descarga y disco; no es una mejora de velocidad: la mayoría de tiempos de render fueron iguales o entre un 1 % y un 3 % menores.

Es relevante ahora porque el ecosistema MiniMax-H3 exige LoRAs de varios GB para inferencia en pocos pasos, lo que complica el despliegue y la distribución en GPUs de consumo. El repo completo ocupa 0,3 GB y se distribuye con la licencia comunitaria MiniMax-H3.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | LoRA (adaptadores de bajo rango) sobre MiniMax-H3 (FL2VA); arquitectura del modelo base no disponible |
| Parametros totales | No disponible (adaptadores: rango 1 y rango 4 en los LoRAs; capacidad original 0,78-1,96 GB) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible; probado sobre checkpoint H3 podado W4A8 |
| Idiomas soportados | No disponibles |
| Licencia | minimax-h3-community-license-agreement (license_name: other) |
| Formato de pesos | safetensors |

Ficheros incluidos:

| Fichero | LoRA original | Tamano original | Tamano | Rango | Peso conservado |
|---|---|---|---|---|---|
| minimax_h3_fl2va_turbo_lightx2v_v1.3_rank1.safetensors | lightx2v FL2V 4-step v1.3 | 1,96 GB | 15 MB | 1 | 97,5 % |
| minimax_h3_fl2va_turbo_silver_dareties_v3.1_rank4.safetensors | silveroxides FL2V v3.1 | 0,98 GB | 79 MB | 4 | 96,2 % |
| minimax_h3_fl2va_turbo_larryvrh_v4_rank4.safetensors | larryvrh v4 step 600 (EMA) | 0,78 GB | 79 MB | 4 | 96,8 % |

## Arquitectura y entrenamiento

Se trata de adaptadores LoRA de rango reducido (rank 1 y rank 4) derivados de LoRAs turbo 4-step existentes, no de un modelo entrenado desde cero. No se especifican los detalles del proceso de destilación o compresión de rango, ni el número de tokens de entrenamiento, ni el conjunto de datos. El dato de calidad que aporta el autor es el porcentaje de actualización de pesos conservada (97,5 %, 96,2 % y 96,8 %), que describe los pesos y no la apariencia del vídeo.

Los adaptadores están pensados para ejecutarse en 4 pasos (larryvrh admite de 6 a 8, con 4 como mínimo) con muestreador euler y planificador simple, CFG 1 y fuerza 1,0. El desplazamiento "shift" se configura en el nodo MiniMaxH3SigmaShift: lightx2v precisa un shift de vídeo/audio de 6/3, mientras que Silver Dareties y larryvrh usan 12/3. Todo el material de la model card (vídeos comparativos) se generó a 4 pasos.

## Capacidades

- Generacion de video a partir de texto (text-to-video) sobre MiniMax-H3 en modo FL2VA, junto con audio asociado.
- Inferencia en muy pocos pasos: 4 pasos con todos los LoRAs; larryvrh en el rango 6-8.
- Reduccion de huella de almacenamiento: de 0,78-1,96 GB a 15-79 MB por adaptador, con 96,2-97,5 % de los pesos originales.
- Compatibilidad con ComfyUI mediante LoraLoaderModelOnly y el nodo MiniMaxH3SigmaShift.
- Preservacion de la generacion de audio: los clips comparativos reproducen primero el sonido del original y luego el de la version reducida.
- No dispone de capacidades de chat, tool calling, agentes, razonamiento ni multilingue: es un adaptador de generacion audiovisual.

## Casos de uso

- Distribucion ligera de LoRAs turbo: incluir los adaptadores en un paquete o contenedor de despliegue de ComfyUI sin arrastrar ficheros de 1-2 GB por variante; el rango reducido reduce el repo a 0,3 GB.
- Renderizado en GPUs de consumo: el autor verifico el comportamiento en una GTX 1660 Super de 6 GB con 32 GB de RAM y checkpoint W4A8 podado, a 768x1344 y 4 pasos, lo que permite generar vídeo en hardware de gama baja.
- Integracion en flujos de ComfyUI existentes: sustituir el LoRA original por el compacto en el mismo grafo (LoraLoaderModelOnly + MiniMaxH3SigmaShift) sin cambiar la configuracion de euler/simple, CFG 1.
- Seleccion de estetica: lightx2v como opcion por defecto (la mas pequena y probada), Silver Dareties para resultados mas ricos y nitidos, larryvrh para un acabado mas suave.
- Iteracion rapida en local: con ficheros de 15-79 MB la carga desde disco del adaptador es inmediata; util en pruebas de seeds y prompts repetidas.
- Experimentacion comparativa de LoRAs turbo: los tres adaptadores permiten comparar variantes sobre el mismo checkpoint y la misma semilla (1) sin almacenar los originales.
- Generacion de clips anime o de movimiento corto: hay referencia externa de una prueba con el fichero lightx2v en un clip de baile anime de 10 segundos con otro checkpoint H3 a 7 pasos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numericos (MMLU, HumanEval, GSM8K, FVD u otros) en la informacion disponible. Los unicos datos cuantitativos publicados por el autor son de fidelidad y tiempos:

| Prueba | Resultado |
|---|---|
| Comparativa prompt/semilla 1, 768x1344, W4A8 pruned H3, GTX 1660 Super 6 GB, 5 escenas (train, jellyfish, flamenco, corgi, owl) | lightx2v: cercano al original; Silver Dareties: la coincidencia mas alta (practicamente el mismo clip en las cinco); larryvrh: cercano con cambios menores (desaparecen mechones en el flamenco) |
| Desviaciones observadas | lightx2v: coleta momentanea en el giro del flamenco; sol brillante detras de los arboles en el buho no presente en el original |
| Velocidad | Sin aceleracion: la mayoria de renders igual o 1-3 % mas cortos; las dos mayores diferencias (buho y medusa de Silver) se atribuyen a variacion normal del equipo |
| Tiempo de render de referencia | Aproximadamente 17 minutos por render en el equipo del autor (text-to-video, 768x1344, 4 pasos, texto ya codificado, incluyendo carga y decodificacion) |

## Requisitos de hardware

- VRAM estimada: no disponible en la informacion; depende del modelo base MiniMax-H3, no del LoRA. Los adaptadores anaden una huella minima (15-79 MB de pesos).
- Pruebas realizadas por el autor: GTX 1660 Super de 6 GB con 32 GB de RAM y checkpoint H3 podado W4A8 a 768x1344, lo que indica viabilidad en GPU consumer de gama baja con una configuracion podada.
- GPU recomendadas: no disponibles en la informacion; el autor solo documenta la GTX 1660 Super.
- Opciones de despliegue: ComfyUI (LoraLoaderModelOnly y MiniMaxH3SigmaShift). No se documentan vLLM, llama.cpp, Ollama ni TGI, que en cualquier caso no aplican a un flujo difusor de video.
- Latencia y throughput: aproximadamente 17 minutos por clip de 768x1344 a 4 pasos en una GTX 1660 Super de 6 GB (texto ya codificado, incluyendo carga y decodificacion). El LoRA compacto no mejora los tiempos de render de forma significativa (0-3 %).
- Almacenamiento: 15 MB / 79 MB / 79 MB por adaptador; repo completo 0,3 GB.

## Comparativa con modelos similares

Comparativa entre los tres adaptadores del propio repo y sus originales:

| Modelo | Tamano | Rango | Pasos minimos | Shift video/audio | Licencia | Fidelidad al original |
|---|---|---|---|---|---|---|
| minimax-h3-mini-turbo-loras (lightx2v) | 15 MB | 1 | 4 | 6 / 3 | MiniMax-H3 community | 97,5 % de pesos; pequenas desviaciones en detalles |
| mini-turbo-loras (Silver Dareties) | 79 MB | 4 | 4 | 12 / 3 | MiniMax-H3 community | 96,2 % de pesos; mejor coincidencia visual |
| mini-turbo-loras (larryvrh) | 79 MB | 4 | 4 (6-8 recomendado) | 12 / 3 | MiniMax-H3 community | 96,8 % de pesos; acabado mas suave |
| lightx2v FL2V 4-step v1.3 (original) | 1,96 GB | no disponible | 4 | no disponible | no disponible | referencia |
| silveroxides FL2V v3.1 (original) | 0,98 GB | no disponible | 4 | no disponible | no disponible | referencia |
| larryvrh v4 step 600 EMA (original) | 0,78 GB | no disponible | 4 | no disponible | no disponible | referencia |

No se dispone de comparativas con alterativas de terceros de la misma categoria (LoRAs turbo de bajo rango para otros modelos de video).

## Limitaciones y advertencias

- Fidelidad aproximada, no exacta: se conserva entre el 96,2 % y el 97,5 % de la actualizacion de pesos, y el autor documenta desviaciones de contenido (una coleta en el flamenco con lightx2v, un sol no presente en el buho).
- Los defectos del original no desaparecen: caras emborronadas en giros rapidos y estatica en el audio en dos de las tres escenas del corgi, presentes tambien con los LoRAs originales.
- No es una optimizacion de velocidad: el ahorro es solo de espacio en disco y de descarga.
- larryvrh advierte de que el movimiento rapido puede emborronarse a 4 pasos; el autor recomienda 6-8 pasos para ese adaptador.
- Los ajustes de pasos, sampler y fuerza distintos de los de lightx2v son los que uso el autor, no una recomendacion oficial; el shift de video de lightx2v difiere del de los otros dos.
- Licencia comunitaria (minimax-h3-community-license-agreement): es necesario revisar el fichero LICENSE del repositorio y la licencia de MiniMax-H3 antes de cualquier uso comercial o redistribucion.
- Idiomas y contexto no documentados; el modelo es un adaptador audiovisual, no un modelo de lenguaje.
- Evaluacion limitada: cinco escenas, una semilla (1), una configuracion de cuantizacion concreta (W4A8 pruned H3) y un unico equipo. La prueba de terceros mencionada (clip de baile anime de 10 segundos, 7 pasos, otro checkpoint H3) compara solo LoRAs pequenos entre si, no con los originales.
- Repositorio recien publicado (creado y actualizado el 2026-12-29) con 0 descargas y 0 likes: sin validacion comunitaria acumulada.

## Enlaces

- Hugging Face: https://huggingface.co/PotatoForge/minimax-h3-mini-turbo-loras
- Civitai: https://civitai.com/models/3098149
- Fichero lightx2v rank 1: https://huggingface.co/PotatoForge/minimax-h3-mini-turbo-loras/resolve/main/minimax_h3_fl2va_turbo_lightx2v_v1.3_rank1.safetensors
- Fichero Silver Dareties rank 4: https://huggingface.co/PotatoForge/minimax-h3-mini-turbo-loras/resolve/main/minimax_h3_fl2va_turbo_silver_dareties_v3.1_rank4.safetensors
- Fichero larryvrh rank 4: https://huggingface.co/PotatoForge/minimax-h3-mini-turbo-loras/resolve/main/minimax_h3_fl2va_turbo_larryvrh_v4_rank4.safetensors
- Modelo base: https://huggingface.co/MiniMaxAI/MiniMax-H3
- LoRA base lightx2v: https://huggingface.co/lightx2v/Minimax-h3-Turbo
- LoRA base silveroxides: https://huggingface.co/silveroxides/MiniMax-H3_tests
- LoRA base larryvrh: https://huggingface.co/larryvrh/MiniMax-H3-Turbo-Lora
- Prueba de terceros en Reddit: https://www.reddit.com/r/StableDiffusion/comments/1ylco9i/tested_10_lowrank_turbo_loras_on_minimax_h3/
