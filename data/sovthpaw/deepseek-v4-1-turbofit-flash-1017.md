# sovthpaw/DeepSeek-V4.1-TurboFit-Flash-1017

## Resumen
DeepSeek-V4.1-TurboFit-Flash-1017 es un paquete de despliegue publicado por el usuario sovthpaw que empaqueta el modelo base deepseek-ai/DeepSeek-V4.1-Flash-1017 junto con el runtime adaptativo TurboFit. No se trata de un modelo nuevo ni de un fine-tune con pesos propios: el repositorio no contiene pesos base (el checkpoint completo ocupa 510 GB en precision completa) y se limita a incluir el binario del motor colibri (Rust, x86_64 Linux), scripts de instalacion y manifiestos de verificacion. El instalador descarga bajo demanda una cuantizacion verificada (UD-IQ1_S, 217 GB) y aplica los adaptadores del pack.

El modelo base pertenece a la familia DeepSeek V4.1, con arquitectura de mezcla de expertos (MoE) cuyo banco de expertos enrutados ocupa 253 GB en nvfp4. La propuesta de TurboFit es servir un contexto minimo de 65.536 tokens en cualquier maquina (desde una GPU de 4 GB hasta un equipo solo con RAM) y escalar la ventana segun el hardware detectado, sin intervencion del usuario. El caso de uso declarado es el de un modelo de gama alta para equipos con mucha memoria: en una configuracion de 2xRTX 3090 con 384 GB de RAM se miden 1,82 tok/s en la primera peticion tras la carga y 5,07 tok/s en caliente.

El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y el autor reconoce explicitamente que este pack no incluye adaptador de harness ni adaptador de bucle porque no existe ninguno aguas arriba para esta familia de modelos. Se trata, por tanto, de un proyecto experimental y de nicho, no de una distribucion consolidada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mezcla de expertos (MoE); detalles de capas no disponibles |
| Parametros totales | No disponible (tamano del checkpoint: 510 GB en precision completa) |
| Parametros activos | No disponible |
| Longitud de contexto | Minimo 65.536 tokens; ampliable segun hardware |
| Tipos de cuantizacion | UD-IQ1_S (217 GB); GGUF publicado por ISTA-DASLab y unsloth; nvfp4 para el banco de expertos |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (descargado por el instalador); pesos base no incluidos en el repo |

## Arquitectura y entrenamiento
El modelo base es DeepSeek-V4.1-Flash-1017, de arquitectura de mezcla de expertos. La model card solo aporta un dato estructural relevante: el banco de expertos enrutados ocupa 253 GB en formato nvfp4, lo que implica que ningun equipo con 48 GB de VRAM puede mantenerlo residente y cualquier motor debe hacer streaming de expertos desde RAM del sistema o desde SSD. No se dispone de informacion sobre numero de tokens de entrenamiento, composicion del dataset, ni sobre si hubo RLHF, DPO u otras fases de alineamiento.

El componente diferencial del pack es TurboFit, un runtime adaptativo que escanea la maquina, elige modelo, ventana de contexto y motor en funcion del hardware detectado y aplica optimizaciones sin preguntar al usuario. El pack incluye el binario `engine/coli` (motor colibri en Rust para x86_64 Linux) y un instalador de un solo comando con modo `--dry-run` que imprime el plan sin modificar nada. El autor indica que el backend CUDA en C para DeepSeek existe en el arbol de fuentes de colibri (`backend_cuda_dsv4.cu`) pero que ningun binario publicado ha sido verificado contra este checkpoint, por lo que no se distribuye. Tampoco se incluye adaptador de harness: el autor afirma haber revisado 56 repositorios de harness-hub sin encontrar ninguno para esta familia.

## Capacidades
- Generacion de texto autoregresiva mediante el modelo base DeepSeek V4.1; no se detallan capacidades especificas en la informacion disponible.
- Servicio de contexto largo: minimo de 65.536 tokens garantizado en cualquier hardware soportado, con ampliacion segun la memoria disponible.
- Ejecucion en configuraciones sin GPU: el pack contempla CPU solo con pesos residentes en RAM y tambien mmap sobre disco.
- Modelo auxiliar Maple 20B-A1B integrado, con 0 MiB de VRAM reservada y streaming desde SSD a RAM del sistema, verificado por inspeccion del mapeo de GPU.
- Instalacion y verificacion automatizadas: el script termina comprobando `/v1/models` y una generacion real de tokens, no solo un health check.
- No se documentan soporte de tool calling, function calling, agentes, capacidades multimodales, audio ni modo de razonamiento extendido.

## Casos de uso
- Conversaciones largas de un solo hilo en equipos con gran cantidad de RAM: con 384 GB de RAM y el build UD-IQ1_S residente, el modelo sostiene una ventana de 65.536 tokens a 5,07 tok/s en caliente, adecuado para analisis de documentos extensos donde la latencia no es critica.
- Evaluacion de modelos de gama alta en laboratorio: el pack permite probar DeepSeek V4.1 en hardware de consumo o estaciones de trabajo sin tener que montar manualmente cuantizaciones, adaptadores y motor.
- Despliegue en infraestructura con GPU de 48 GB o menos mediante streaming de expertos: el banco de expertos de 253 GB en nvfp4 se transfiere por PCIe en cada token, lo que limita el rendimiento al ancho de banda del bus (el autor estima un techo de 5,07 tok/s implicando 10,2 GB/s).
- Pruebas de concepto de inferencia en CPU pura: con los pesos residentes en RAM, el modelo alcanza 10,11 tok/s de prefill y 5,07 tok/s de decode, suficiente para validar pipelines sin GPU.
- Escenarios de recuperacion o archivado de conocimiento con contexto muy largo: la ventana minima de 65.536 tokens permite introducir manuales o expedientes completos en una sola peticion.
- Integracion en entornos con requisitos de trazabilidad: el pack incluye `HASHES.sha256` por fichero y `manifest.json` con la maquina de construccion y la receta exacta, lo que facilita auditorias de reproducibilidad.
- No se recomienda como modelo de uso diario: el propio autor indica que la misma maquina ejecuta Qwen4 a 104,58 tok/s con ventana de 1M y que este pack es un escalon superior, no el valor por defecto.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks de calidad (MMLU, HumanEval, GSM8K u otros) en la informacion disponible. Los unicos datos numericos son mediciones de rendimiento del propio pack en 2xRTX 3090 con 384 GB de RAM:

| Metrica | Valor | Notas |
|---|---|---|
| Decode en caliente (UD-IQ1_S) | 5,07 tok/s | Mediana de tres muestras en caliente |
| Decode primera peticion tras carga | 1,82 tok/s | Marcado como frio |
| Prefill (CPU, residente en RAM) | 10,11 tok/s | Equipo de 384 GB |
| Tiempo de carga | 690 s | RSS de 108,7 GiB |
| Prefill con mmap sobre HDD 7200 rpm | 0,03 tok/s | 8 tokens en 261 s |
| Techo PCIe con expertos en GPU | 5,07 tok/s | Implica 10,2 GB/s con banco de 253 GB en nvfp4 |

El autor incluye una correccion fechada el 2026-12-08 en la que retira cifras anteriores (18,36 / 21,56 / 48,10 / 102,33 / 104,58 / 278,67 / 4,46 tok/s) por pertenecer a Qwen4-35B-A3B, y un parrafo sobre capas Gated DeltaNet que correspondia a Flash-Next. Las cifras de Qwen4 (104,58 tok/s con ventana de 1M) se citan como referencia comparativa en la misma maquina.

## Requisitos de hardware
- VRAM: el modelo no cabe residente en ninguna GPU de 48 GB o menos; el banco de expertos enrutados ocupa 253 GB en nvfp4. En el ejemplo medido con 2xRTX 3090 los expertos se escalonan a las tarjetas y cruzan el bus PCIe en cada token.
- RAM del sistema: el build UD-IQ1_S ocupa 217 GB en disco; con residencia en RAM el RSS medido es de 108,7 GiB en un equipo de 384 GB.
- Almacenamiento: se recomienda SSD o NVMe. Con mmap sobre un HDD de 7200 rpm el prefill cae a 0,03 tok/s (8 tokens en 261 s), lo que hace la configuracion inutilizable en la practica.
- GPU recomendadas: no hay recomendacion explicita en la informacion disponible; el autor senala que el modelo debe ejecutarse donde pueda residir y que para GPU conviene Qwen4-35B-A3B.
- Cabe en GPU de consumo: no de forma residente. El pack esta pensado para streaming de expertos o para ejecucion en RAM.
- Opciones de despliegue: runtime TurboFit con motor colibri (`engine/coli`, Rust, x86_64 Linux), instalador `./install.sh` con modo `--dry-run`, script `scripts/turbofit-stack up` y el instalador remoto `turbofit-up`. Se mencionan GGUF publicados por ISTA-DASLab y unsloth, lo que abre la puerta a otros motores GGUF, aunque no se detallan en la informacion disponible.
- Latencia y throughput: 5,07 tok/s de decode en caliente y 10,11 tok/s de prefill en el equipo de referencia; 690 s de carga inicial.
- Modelo auxiliar: Maple 20B-A1B con 0 MiB de VRAM, streaming desde SSD a RAM del sistema.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento medido | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4.1-TurboFit-Flash-1017 | No disponible (checkpoint de 510 GB) | Min. 65.536, ampliable | 5,07 tok/s decode en caliente (2xRTX 3090 + 384 GB RAM) | MIT | Pack en HF, 0 descargas |
| Qwen4-TurboFit-35B-A3B | 35B totales, A3B activos | 1M | 104,58 tok/s en la misma maquina | No disponible | Pack en HF del mismo autor |
| Qwen3.8-TurboFit-Flash-Next | No disponible | No disponible | No disponible | No disponible | Pack en HF del mismo autor |

El autor presenta los tres packs como escalones de un mismo proyecto: Qwen4-TurboFit-35B-A3B es el valor por defecto (funciona desde 2 GB de VRAM o solo con RAM), Qwen3.8-TurboFit-Flash-Next es el escalon siguiente y DeepSeek-V4.1-TurboFit-Flash-1017 es la cima, solo viable donde el hardware pueda servirlo. No se dispone de comparativas con modelos externos al proyecto.

## Limitaciones y advertencias
- El repositorio no contiene pesos base: son 510 GB en precision completa que el instalador descarga por separado. El tamano del repo en Hugging Face es de 0,0 GB.
- No incluye adaptador de harness ni adaptador de bucle; el autor lo declara explicitamente tras revisar 56 repositorios de harness-hub.
- No se distribuye binario CUDA en C verificado contra este checkpoint; solo se incluye el motor colibri en Rust para x86_64 Linux.
- El rendimiento es muy bajo para uso interactivo: 5,07 tok/s en caliente y 1,82 tok/s en la primera peticion. El autor lo describe como apto para conversaciones largas unicas, no como modelo de uso diario.
- El rendimiento depende criticamente de la residencia en memoria: con mmap sobre disco magnetico el prefill cae a 0,03 tok/s.
- El modelo no cabe residente en GPU de 48 GB o menos; el streaming de expertos por PCIe impone un techo de aproximadamente 5 tok/s.
- No hay datos de benchmarks de calidad, idiomas soportados, sesgos ni tasas de alucinacion en la informacion disponible.
- La model card contiene una correccion que retira cifras y descripciones tecnicas erroneas de una version anterior; conviene verificar cualquier dato heredado de copias antiguas de la ficha.
- El proyecto tiene 0 descargas y 0 likes, y el modelo base es de una version (V4.1-Flash-1017) no contrastada con documentacion publica en la informacion disponible; el soporte de la comunidad es inexistente.
- La licencia MIT del pack no aclara necesariamente los terminos del modelo base DeepSeek, que no se detallan en la informacion disponible; conviene revisar la licencia upstream antes de un uso comercial.

## Enlaces
- Repositorio Hugging Face: https://huggingface.co/sovthpaw/DeepSeek-V4.1-TurboFit-Flash-1017
- Proyecto TurboFit en GitHub: https://github.com/SouthpawIN/turbofit
- Instalador remoto: https://raw.githubusercontent.com/SouthpawIN/turbofit/main/scripts/turbofit-up
- Pack Qwen4-TurboFit-35B-A3B: https://huggingface.co/sovthpaw/Qwen4-TurboFit-35B-A3B
- Pack Qwen3.8-TurboFit-Flash-Next: https://huggingface.co/sovthpaw/Qwen3.8-TurboFit-Flash-Next
- Modelo base: deepseek-ai/DeepSeek-V4.1-Flash-1017 (sin URL directa en la informacion disponible)
