# Xylolabs/pi05-base-Tenstorrent-Tensix

## Resumen

pi05-base-Tenstorrent-Tensix es un paquete de componentes de pesos derivado de `lerobot/pi05_base`, el modelo de vision-lenguaje-accion (VLA) pi0.5 de LeRobot, preparado por Xylolabs para su despliegue sobre aceleradores Tenstorrent Tensix (Wormhole y Blackhole). No se trata de un modelo completo, sino de un extracto cuantizado y reempaquetado: concretamente, el primer bloque del codificador de vision SigLIP en precision FP32, con la geometria adaptada a la rejilla nativa de tensor operations de TT-NN.

El problema que aborda es la portabilidad de modelos roboticos VLA hacia hardware NPU no-GPU, donde las estructuras de cuantizacion de bajo bit ancho (bloques de 16 elementos BFP, `bfloat8_b` y `bfloat4_b`) requieren una preparacion especifica de los pesos que no existe en los checkpoints originales de LeRobot. El modelo base pi0.5 tiene del orden de 3,35 mil millones de parametros y combina un backbone vision-lenguaje SigLIP/PaliGemma con un experto de accion (action expert), lo que permite planificar y ejecutar tareas de manipulacion robotica a partir de instrucciones en lenguaje natural.

Es relevante ahora porque el repositorio publica, junto a los pesos, una evaluacion cerrada en los tres conjuntos de LIBERO (Spatial, Goal y LIBERO-10) con 150 episodios por brazo en MuJoCo, mostrando que la cuantizacion a `bfloat4_b` con GPTQ conserva el 92,7% de exito frente al 95,3% de BF16. El repositorio ocupa 0,1 GB, usa licencia Gemma heredada y esta etiquetado unicamente en ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | VLA (vision-lenguaje-accion) basada en SigLIP/PaliGemma como backbone vision-lenguaje mas un expert de accion; el paquete publicado contiene el bloque 0 de vision SigLIP (hidden 1152, 16 cabezas, MLP 4304, GELU tanh, LayerNorm eps 1e-6, QKV fusionado en orden Q-K-V) |
| Parametros totales | 3,35B en el modelo base `lerobot/pi05_libero_finetuned_v044`; el paquete publicado solo incluye los pesos del primer bloque vision (no disponible el conteo aislado) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | FP32 en el paquete publicado; evaluado con BF16, `bfloat8_b` (RTN), `bfloat4_b` (GPTQ) y mixto VLM `bfloat8_b` + expert `bfloat4_b` en rejilla BFP de bloque 16 |
| Idiomas soportados | en |
| Licencia | gemma (Gemma Terms of Use y Prohibited Use Policy heredadas; backbone Apache 2.0 en `APACHE_LICENSE`; codigo en `CODE_LICENSE`) |
| Formato de pesos | safetensors, float32 |

## Arquitectura y entrenamiento

El modelo base pi0.5 es un modelo de vision-lenguaje-accion orientado a robots que fusiona una torre de percepcion visual SigLIP (la misma familia de encoder empleada en PaliGemma 3B), una torre de comprension de lenguaje y un experto de accion que emite las acciones de control. La ficha cita el informe tecnico arXiv:2504.16054 y los checkpoints `lerobot/pi05_base`, `lerobot/pi05_libero_finetuned_v044` y `google/paligemma-3b-pt-224` como referencias. De la model card se deduce que el backbone VLM tiene aproximadamente 3,35B de parametros y que la fine-tuning sobre LIBERO se realizo sobre la variante `v044`; no se detallan en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo RLHF o DPO.

La innovacion de esta publicacion es la preparacion de pesos para las NPU Tenstorrent: los pesos se reempaquetan en un formato compatible con la rejilla nativa TT-NN `[in, out]` de bloque 16 en aritmetica BFP (`bfloat8_b` y `bfloat4_b`), y se describen 452 lineales cuantizadas del transformador del modelo de 3,35B. El paquete concreto incluye un unico directorio, `siglip-block0-fp32/`, con 0,06 GB de pesos FP32 del primer bloque vision y un cargador (`load_components.py`) que expone `iter_component(folder, "vision_first_block")` para recorrer los tensores. No se publican tecnicas como decodificacion especulativa ni atencion lineal en la informacion disponible.

## Capacidades

- Percepcion visual para robotica: el modelo base procesa imagenes (torre SigLIP) junto con instrucciones en lenguaje natural para producir acciones de manipulacion.
- Generacion de acciones de control en entornos tipo LIBERO (Spatial, Goal, LIBERO-10) con evaluacion cerrada en MuJoCo.
- Comprension de instrucciones en ingles (unico idioma declarado en la model card).
- Ejecucion multi-paso en entornos simulados: las tareas de LIBERO requieren secuencias de acciones dependientes de la observacion visual.
- Carga de pesos en hardware Tenstorrent Tensix (Wormhole, Blackhole) mediante TT-NN y el paquete de componentes.
- Cuantizacion configurable a nivel de bloque: el modelo soporta variantes BF16, `bfloat8_b` (RTN), `bfloat4_b` (GPTQ) y mixto VLM/expert para ajustar el compromiso precision/prestaciones.
- No hay evidencia en la informacion disponible de soporte de tool calling, function calling, modo thinking, audio o capacidades de vision general mas alla del encoder SigLIP del modelo base.

## Casos de uso

- Manipulacion robotica en simulacion LIBERO: ejecutar tareas de pick-and-place y reorganizacion con instrucciones en lenguaje natural; el modelo base esta especificamente fine-tuneado para estos conjuntos y el paquete permite reproducir los resultados de 150 episodios por precision.
- Despliegue en aceleradores Tenstorrent Wormhole o Blackhole: cargar los pesos en la rejilla BFP nativa para correr inferencia VLA sin GPU, usando `bfloat8_b` o `bfloat4_b` segun el presupuesto de latencia y la tolerancia a error.
- Investigacion en cuantizacion de bajo bit ancho para robotica: el paquete y la evaluacion de LIBERO permiten medir el impacto de `bfloat4_b` GPTQ frente a RTN y BF16 en exito de tarea, error de accion (OL nRMSE) y deriva del efector final (EEF drift).
- Integracion en pipelines de robotica con LeRobot: el checkpoint derivado de `lerobot/pi05_base` mantiene las convenciones de los VLA de LeRobot, lo que facilita probar la variante cuantizada frente al baseline original en un mismo loop de evaluacion.
- Prototipado de agentes roboticos de un solo brazo: el modelo consume observacion visual e instruccion textual y produce comandos de efector final, adecuado para tareas de mesa con objetos conocidos.
- Referencia para desarrollo de kernels TT-NN: el bloque 0 de SigLIP en FP32 y el cargador de componentes sirven como caso de prueba de dimensiones y precision para validar kernels de atencion, MLP con GELU tanh y LayerNorm en TT-Metal.

## Benchmarks y rendimiento

Evaluacion cerrada sobre LIBERO con `lerobot/pi05_libero_finetuned_v044` (`7152f13e34c6`, 3,35B, 452 lineales cuantizadas del transformador), 50 episodios emparejados en MuJoCo por suite y 150 por brazo, en la rejilla BFP de bloque 16 de TT-NN:

| Precision | Spatial (50) | Goal (50) | LIBERO-10 (50) | Combined (150) | OL Cos | OL nRMSE | EEF drift |
|---|---:|---:|---:|---:|---:|---:|---:|
| BF16 | 94,0% | 96,0% | 96,0% | 143/150 (95,3%) | 1,0000 | 0,000 | 0,00 cm |
| `bfloat8_b` (RTN) | 96,0% | 94,0% | 94,0% | 142/150 (94,7%) | 0,9996 | 0,027 | 1,21 cm |
| `bfloat4_b` (GPTQ) | 94,0% | 92,0% | 92,0% | 139/150 (92,7%) | 0,9975 | 0,071 | 1,68 cm |
| VLM `bfloat8_b` + Expert `bfloat4_b` | 96,0% | 96,0% | 86,0% | 139/150 (92,7%) | 0,9979 | 0,067 | 2,91 cm |
| `bfloat4_b` (RTN) | 94,0% | 84,0% | 84,0% | 131/150 (87,3%) | 0,9956 | 0,095 | 3,15 cm |

La tabla muestra que la cuantizacion GPTQ a 4 bits recupera 5,4 puntos porcentuales de exito combinado frente a RTN a 4 bits, con menor deriva del efector final (1,68 cm frente a 3,15 cm). No se han publicado resultados de benchmarks de MMLU, HumanEval, GSM8K u otros estandar de lenguajes en la informacion disponible.

## Requisitos de hardware

- VRAM/DRAM: el paquete publicado ocupa 0,1 GB en total y el directorio `siglip-block0-fp32/` solo 0,06 GB en FP32; el modelo base completo ronda los 3,35B parametros, pero la informacion disponible no detalla su huella en memoria por precision.
- Aceleradores objetivo: NPU Tenstorrent Tensix (Wormhole y Blackhole). No se indica compatibilidad con GPU NVIDIA o AMD en la informacion disponible.
- GPU de consumo: no disponible; el diseno esta orientado a NPU Tenstorrent, no a GPU.
- Opciones de despliegue: TT-NN y TT-Metal (`tenstorrent/tt-metal`), con la guia de ejecucion del Model Zoo de Xylolabs y el cargador `load_components.py` incluido en el repositorio. No se documenta soporte de vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento LIBERO | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| pi05-base-Tenstorrent-Tensix | 3,35B (modelo base); bloque vision aislado en el paquete | no disponible | 92,7% combinado con `bfloat4_b` GPTQ (139/150) | gemma | Hugging Face, 38 descargas |
| `lerobot/pi05_base` | 3,35B (familia pi0.5) | no disponible | no disponible en informacion | no disponible en informacion | Hugging Face |
| `lerobot/pi05_libero_finetuned_v044` | 3,35B | no disponible | 95,3% en BF16 (143/150) | no disponible en informacion | Hugging Face |
| `google/paligemma-3b-pt-224` | ~3B | no disponible | no aplica (modelo vision-lenguaje, no VLA) | no disponible en informacion | Hugging Face |

## Limitaciones y advertencias

- El paquete no es un modelo completo: solo contiene el primer bloque del encoder de vision SigLIP, no el modelo pi0.5 integro, por lo que no puede usarse por si solo para inferencia VLA.
- Las evaluaciones se han medido sobre `lerobot/pi05_libero_finetuned_v044`, no sobre `lerobot/pi05_base` original, y en simulacion MuJoCo; el rendimiento en robots reales no esta documentado.
- La cuantizacion a `bfloat4_b` con RTN degrada el exito combinado al 87,3% y aumenta la deriva del efector final a 3,15 cm, insuficiente para tareas de alta precision; se recomienda GPTQ o precisiones mayores.
- El modo mixto VLM `bfloat8_b` + Expert `bfloat4_b` cae al 86,0% en LIBERO-10, por debajo de las configuraciones homogeneas a 8 bits.
- La licencia Gemma impone las Gemma Terms of Use y la Prohibited Use Policy; es necesario revisar su compatibilidad con fines comerciales y de despliegue antes de usar el modelo en produccion.
- Existe una posible contradiccion en la documentacion del repositorio: el checkpoint evaluado se identifica como `pi05_libero_finetuned_v044`, pero el modelo declarado como base es `pi05_base`; conviene verificar que la variante usada coincide con el despliegue previsto.
- Solo se declara soporte de ingles, sin datos de rendimiento multilingue.
- El proyecto se identifica como independiente y no afiliado a Tenstorrent Inc.; las marcas Tenstorrent, Tensix, Blackhole y Wormhole pertenecen a Tenstorrent Inc.
- No se documentan sesgos conocidos en la informacion disponible; el riesgo de alucinacion en respuestas textuales del VLM no esta cuantificado.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/pi05-base-Tenstorrent-Tensix
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Checkpoint evaluado: https://huggingface.co/lerobot/pi05_libero_finetuned_v044
- Backbone de referencia: https://huggingface.co/google/paligemma-3b-pt-224
- Paper: https://huggingface.co/papers/2504.16054
- Guia de ejecucion del Model Zoo: https://modelzoo.xylolabs.com/m/pi05-base-tenstorrent-tensix/
- Repositorio TT-Metal: https://github.com/tenstorrent/tt-metal
- Repositorio de cuantizacion BFP/GPTQ de Xylolabs: https://github.com/XylolabsInc/tensix-bfp-gptq
- BENCHEMARKS.md y ficheros de licencia (`GEMMA_TERMS.txt`, `GEMMA_PROHIBITED_USE_POLICY.txt`, `APACHE_LICENSE`, `CODE_LICENSE`, `NOTICE`): incluidos en el propio repositorio de Hugging Face
