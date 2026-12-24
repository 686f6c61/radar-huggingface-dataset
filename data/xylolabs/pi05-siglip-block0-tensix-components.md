# Xylolabs/pi05-SigLIP-Block0-Tensix-Components

## Resumen

`Xylolabs/pi05-SigLIP-Block0-Tensix-Components` es un paquete de componentes de pesos, no un modelo completo: contiene los pesos en FP32 del primer bloque del codificador de vision SigLIP extraidos de `lerobot/pi05_base` y preparados para su uso en NPUs Tenstorrent Tensix (Wormhole, Blackhole). Lo publica Xylolabs, un proyecto comunitario independiente no afiliado a Tenstorrent Inc., y deriva de la familia pi0.5 de LeRobot, un modelo vision-language-action (VLA) para robotica.

El paquete ocupa aproximadamente 0,1 GB y se organiza en la carpeta `siglip-block0-fp32/`, con un cargador Python (`load_components.py`) que expone los tensores del bloque de vision. La geometria esperada es la del bloque SigLIP original: dimension oculta de 1152, 16 cabezas de atencion, MLP de 4304, activacion GELU tanh, LayerNorm con epsilon 1e-6 y proyeccion QKV fusionada en orden Q-K-V.

Su relevancia es de nicho: sirve como pieza de referencia para portar y validar la cuantizacion de pi0.5 sobre hardware Tensix. La model card documenta una evaluacion LIBERO de bucle cerrado del modelo completo fine-tuneado `lerobot/pi05_libero_finetuned_v044` con distintas precisiones BFP, lo que permite comparar la perdida de rendimiento introducida por la cuantizacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Bloque de vision SigLIP (transformer) extraido de pi0.5; no es un modelo completo |
| Parametros totales | No disponible para el componente; el modelo base pi0.5 tiene 3,35B |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | FP32 en este repositorio; la evaluacion del modelo base cubre BF16, `bfloat8_b` (RTN y GPTQ) y `bfloat4_b` (RTN y GPTQ) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Gemma Terms of Use y Prohibited Use Policy; backbone con Apache 2.0 |
| Formato de pesos | Safetensors (float32) |

## Arquitectura y entrenamiento

El repositorio no entrena ningun modelo: extrae y reempaqueta el primer bloque del codificador SigLIP de `lerobot/pi05_base` en precision FP32. El bloque sigue la geometria SigLIP estandar: hidden 1152, 16 cabezas, MLP 4304, GELU tanh, LayerNorm con epsilon 1e-6 y QKV fusionado en orden Q-K-V. El cargador expone los tensores mediante `iter_component(folder, "vision_first_block")`.

La informacion de entrenamiento del modelo base no se detalla en la model card mas alla de las citas a `lerobot/pi05_base`, `arXiv:2504.16054` y `google/paligemma-3b-pt-224`. La evaluacion documentada se realiza sobre el modelo completo fine-tuneado `lerobot/pi05_libero_finetuned_v044` (3,35B parametros, 452 lineales de transformer cuantizadas) con la grilla BFP block-16 nativa de TT-NN en tres suites LIBERO, 50 episodios MuJoCo emparejados por suite (150 por brazo).

## Capacidades

- Paquete de pesos de un unico bloque de vision SigLIP en FP32, listo para cargar en NPUs Tensix (Wormhole, Blackhole).
- Carga programatica de tensores por nombre y shape mediante `load_components.py` con `iter_component`.
- Compatibilidad con la grilla de cuantizacion BFP block-16 nativa de TT-NN para validacion de portes.
- El modelo base pi0.5 es un VLA de robotica: percepcion visual y generacion de acciones para control de robot.
- La evaluacion LIBERO demuestra tareas de manipulacion en bucle cerrado (Spatial, Goal, LIBERO-10).
- No soporta tool calling, agentes ni generacion de texto general en este repositorio.
- Multilingue: no; solo ingles segun los metadatos.

## Casos de uso

- Validacion de portes a Tensix: cargar el bloque de vision FP32 y comparar salidas frente al bloque SigLIP original para verificar fidelidad numerica antes de cuantizar.
- Banco de pruebas de cuantizacion BFP: usar los pesos FP32 como referencia para medir el error de `bfloat8_b` y `bfloat4_b` con GPTQ o RTN.
- Integracion en el Model Zoo de Xylolabs: seguir la guia `modelzoo.xylolabs.com/m/pi05-base-tenstorrent-tensix/` para ejecutar pi0.5 en Wormhole o Blackhole junto con `tenstorrent/tt-metal`.
- Desarrollo de kernels TT-NN: el bloque de 1152/4304 con QKV fusionado en orden Q-K-V sirve como caso concreto para optimizar atencion y MLP en Tensix.
- Reproduccion de la evaluacion LIBERO: combinar este componente con el resto de pesos de pi0.5 para repetir los resultados de las tres suites (150 episodios por brazo).
- Analisis de deriva en control de robot: comparar las metricas de la model card (coseno OL, nRMSE, deriva EEF) entre precisiones para elegir el compromiso adecuado en produccion.

## Benchmarks y rendimiento

Evaluacion LIBERO en bucle cerrado sobre `lerobot/pi05_libero_finetuned_v044`, 50 episodios por suite y 150 por brazo:

| Precision | Spatial (50) | Goal (50) | LIBERO-10 (50) | Combinado (150) | OL Cos | OL nRMSE | Deriva EEF |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| BF16 | 94,0% | 96,0% | 96,0% | 143/150 (95,3%) | 1,0000 | 0,000 | 0,00 cm |
| `bfloat8_b` (RTN) | 96,0% | 94,0% | 94,0% | 142/150 (94,7%) | 0,9996 | 0,027 | 1,21 cm |
| `bfloat4_b` (GPTQ) | 94,0% | 92,0% | 92,0% | 139/150 (92,7%) | 0,9975 | 0,071 | 1,68 cm |
| VLM `bfloat8_b` + Expert `bfloat4_b` | 96,0% | 96,0% | 86,0% | 139/150 (92,7%) | 0,9979 | 0,067 | 2,91 cm |
| `bfloat4_b` (RTN) | 94,0% | 84,0% | 84,0% | 131/150 (87,3%) | 0,9956 | 0,095 | 3,15 cm |

No se han publicado resultados de benchmarks de MMLU, HumanEval o GSM8K en la informacion disponible, al no tratarse de un modelo de lenguaje general.

## Requisitos de hardware

- El componente FP32 ocupa unos 0,06 GB en `siglip-block0-fp32/`; el repositorio completo ronda 0,1 GB.
- Hardware objetivo declarado: NPUs Tenstorrent Tensix, generaciones Wormhole y Blackhole.
- No esta pensado para GPUs convencionales; la carga en PyTorch es posible solo como referencia de tensores, sin pipeline de inferencia.
- Para ejecutar el modelo pi0.5 completo se requiere el resto de pesos y el stack `tenstorrent/tt-metal`; los requisitos concretos de memoria no se detallan en la model card.
- No se indican latencia ni throughput medidos.
- Despliegue: via el Model Zoo de Xylolabs y un script de carga en Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI.

## Comparativa con modelos similares

No disponible. No se especifican modelos comparables de componentes SigLIP para Tensix en la informacion proporcionada. Como referencia, el modelo base completo es `lerobot/pi05_base` (pi0.5, 3,35B parametros) y su variante fine-tuneada `lerobot/pi05_libero_finetuned_v044`.

## Limitaciones y advertencias

- No es un modelo ejecutable: contiene solo el primer bloque de vision SigLIP y requiere el resto de componentes de pi0.5.
- La licencia Gemma Terms of Use y su Prohibited Use Policy imponen restricciones adicionales al backbone Apache 2.0; revisar `GEMMA_TERMS.txt`, `GEMMA_PROHIBITED_USE_POLICY.txt` y `NOTICE` antes de uso comercial.
- Solo se declara soporte de ingles.
- Especifico de hardware Tensix: no hay garantia de funcionamiento fuera de Wormhole o Blackhole.
- El modelo base es un VLA de robotica; no debe esperarse generacion de texto general ni razonamiento conversacional.
- Riesgo de deriva en control de robot al bajar precision: `bfloat4_b` con RTN reduce LIBERO-10 del 96,0% al 84,0% y aumenta la deriva EEF a 3,15 cm.
- Proyecto comunitario independiente, sin respaldo de Tenstorrent Inc.; las marcas citadas pertenecen a sus titulares.
- 23 descargas y 0 likes: soporte comunitario muy limitado y poca validacion externa.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/pi05-SigLIP-Block0-Tensix-Components
- Modelo base: https://huggingface.co/lerobot/pi05_base
- Fine-tune evaluado: https://huggingface.co/lerobot/pi05_libero_finetuned_v044
- Paper: https://huggingface.co/papers/2504.16054 (arXiv:2504.16054)
- Backbone SigLIP/PaliGemma: https://huggingface.co/google/paligemma-3b-pt-224
- Guia del Model Zoo: https://modelzoo.xylolabs.com/m/pi05-base-tenstorrent-tensix/
- Repositorio TT-Metal: https://github.com/tenstorrent/tt-metal
- Repositorio de cuantizacion: https://github.com/XylolabsInc/tensix-bfp-gptq
