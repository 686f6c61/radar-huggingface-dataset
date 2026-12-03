# prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview-NVFP4-GGUF

## Resumen

OpenSCAD-Code-Qwen3.5-Preview-NVFP4-GGUF es una compilacion cuantizada en formato NVFP4 y GGUF del modelo OpenSCAD-Code-Qwen3.5-Preview, un ajuste fino de Qwen3.5-9B orientado a la generacion de codigo OpenSCAD (`.scad`) a partir de descripciones en lenguaje natural. El modelo traduce instrucciones textuales en codigo de modelado 3D parametrico para formas geometricas, componentes mecanicos, objetos funcionales y disenos estructurales. Lo desarrolla prithivMLmods y se distribuye con licencia Apache 2.0.

La relevancia de esta version concreta reside en su cuantizacion NVFP4, pensada para aprovechar los Tensor Cores FP4 nativos de las GPU NVIDIA Blackwell (RTX Pro 6000, serie RTX 50, B200, B300). Con 9.197.094.384 parametros totales y un peso de fichero de 8,46 GB, reduce el uso de memoria frente a los pesos en precision completa y acelera la inferencia en hardware compatible. Ademas, incorpora cabeceras de Multi-Token Prediction (MTP) que permiten decodificacion especulativa sin un modelo borrador separado.

Se trata de un modelo experimental y en estado preview: el propio autor advierte de que puede generar artefactos y de que el codigo producido puede requerir inspeccion, depuracion y refinamiento manual. El pipeline declarado es `image-text-to-text`, con soporte multimodal mediante el fichero de proyeccion `mmproj-bf16.gguf`, y el unico idioma declarado es el ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer basada en Qwen3.5 (familia Qwen3.5-9B), con cabeceras Multi-Token Prediction (MTP) para decodificacion especulativa |
| Parametros totales | 9.197.094.384 |
| Parametros activos | No aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | NVFP4 (fichero principal, 8,46 GB); mmproj en BF16 (922 MB) |
| Idiomas soportados | Ingles (`en`) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (con extension MTP para decodificacion especulativa) |

## Arquitectura y entrenamiento

El modelo parte de Qwen3.5-9B y se ajusta mediante SFT sobre aproximadamente 11.000 muestras del dataset `prithivMLmods/OpenSCAD-Code-to-3D-50K-HF`, orientadas a la generacion de codigo OpenSCAD a partir de texto. La arquitectura es un transformer de la familia Qwen3.5 con capacidades multimodales (pipeline `image-text-to-text`), lo que permite procesar entradas de imagen y texto. No se detalla en la informacion disponible el numero de tokens de entrenamiento, la composicion completa del dataset ni si se aplicaron fases de RLHF o DPO.

La innovacion tecnica destacable es la integracion de Multi-Token Prediction (MTP) directamente en los pesos del GGUF: en lugar de requerir un modelo borrador externo para decodificacion especulativa, el fichero incluye cabeceras de salida adicionales que predicen varios tokens futuros en un unico paso forward, acelerando la inferencia local. La cuantizacion se realizo con GPTQ sobre NVFP4 para estabilizar y optimizar la compresion, buscando preservar la precision cercana a los pesos completos. La cuantizacion se genero con llama.cpp.

## Capacidades

- Generacion de codigo OpenSCAD (`.scad`) parametrico a partir de descripciones en lenguaje natural.
- Modelado 3D de formas geometricas, componentes mecanicos, objetos funcionales y disenos estructurales.
- Capacidades multimodales (image-text-to-text) mediante el fichero de proyeccion `mmproj-bf16.gguf`.
- Decodificacion especulativa integrada mediante MTP, sin modelo borrador separado.
- Generacion de texto conversacional y de codigo en general, heredada de la base Qwen3.5-9B.
- Soporte de tool calling / function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades multilingues: limitadas al ingles segun la model card.
- Modo thinking, vision o audio especiales: solo se confirma vision mediante el mmproj; otros modos no disponibles.

## Casos de uso

- Generacion de piezas parametricas CAD: el modelo convierte una descripcion textual ("soporte en L con dos taladros de 5 mm") en codigo OpenSCAD editable, adecuado para prototipado rapido de componentes mecanicos.
- Automatizacion de diseno 3D en pipelines: integrado via llama.cpp, puede generar ficheros `.scad` en lote a partir de catalogos de descripciones, reduciendo el trabajo manual de modelado.
- Educacion en diseno parametrico: sirve como asistente que traduce conceptos descritos en lenguaje natural a codigo OpenSCAD comprensible y modificable por estudiantes.
- Prototipado de objetos funcionales: util para generar variantes de un diseno cambiando parametros descritos en texto, con inspeccion y refinamiento manual posteriores.
- Asistencia a disenadores con entrada visual: gracias al mmproj, puede recibir imagenes de referencia y ayudar a traducirlas en codigo de modelado.
- Despliegue local en estaciones con GPU Blackwell: su cuantizacion NVFP4 y su tamano (8,46 GB) permiten ejecutarlo en hardware de consumo de la serie RTX 50 o en estaciones RTX Pro 6000, con aceleracion FP4 y decodificacion especulativa MTP.
- Generacion de codigo de estructuras y geometrias complejas: adecuado para crear andamiajes, rejillas y formas repetitivas mediante bucles y modulos de OpenSCAD.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: aproximadamente 8,5-9 GB para el fichero NVFP4 principal; anadir ~1 GB adicional si se usa el mmproj BF16 para vision.
- GPU recomendadas: NVIDIA Blackwell con soporte FP4 nativo, como RTX Pro 6000, serie RTX 50, B200 y B300 (SM120, GB202).
- Cabe en GPU de consumo: si, en modelos de la serie RTX 50 con al menos 12 GB de VRAM; en GPU sin soporte FP4 nativo el rendimiento sera menor.
- Opciones de despliegue: llama.cpp (llama-cli, llama-server), y por extension cualquier frontend compatible con GGUF como Ollama o interfaces basadas en llama.cpp; el pipeline declarado es text-generation-inference.
- Latencia y throughput estimados: no disponibles; la decodificacion especulativa MTP y los Tensor Cores FP4 estan disenados para acelerar la inferencia en hardware Blackwell.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Enfoque |
|---|---|---|---|---|---|
| OpenSCAD-Code-Qwen3.5-Preview-NVFP4-GGUF | 9,2 B | No disponible | NVFP4 / GGUF | Apache 2.0 | OpenSCAD / CAD |
| OpenSCAD-Code-Qwen3.5-Preview (base) | 9,2 B | No disponible | Pesos completos | Apache 2.0 | OpenSCAD / CAD |
| Qwen3.5-9B (modelo base original) | 9 B | No disponible | Multiples | No disponible en la informacion | Proposito general |

No se dispone de datos de rendimiento comparativo entre estos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Modelo experimental y en estado preview: el autor advierte de que puede generar artefactos y de que la version estable aun no se ha publicado.
- El codigo OpenSCAD generado puede requerir inspeccion, depuracion y refinamiento manual antes de su uso.
- Idioma limitado al ingles; no se declara soporte de castellano.
- Longitud de contexto no documentada, lo que dificulta planificar tareas con entradas largas.
- Riesgo de alucinacion inherente a los modelos generativos de codigo; conviene validar la sintaxis y la geometria resultante.
- La cuantizacion NVFP4 esta optimizada para hardware Blackwell; en GPU sin soporte FP4 nativo el rendimiento y la fidelidad pueden degradarse.
- Sesgos conocidos: no disponibles en la informacion proporcionada.
- Licencia Apache 2.0: permite uso comercial, pero al tratarse de un preview conviene evaluar su estabilidad antes de llevarlo a produccion.

## Enlaces

- Hugging Face: https://huggingface.co/prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview-NVFP4-GGUF
- Modelo base: https://huggingface.co/prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview
- Dataset: https://huggingface.co/datasets/prithivMLmods/OpenSCAD-Code-to-3D-50K-HF
- Fichero NVFP4: https://huggingface.co/prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview-NVFP4-GGUF/blob/main/OpenSCAD-Code-Qwen3.5-Preview-NVFP4.gguf
- Fichero mmproj BF16: https://huggingface.co/prithivMLmods/OpenSCAD-Code-Qwen3.5-Preview-NVFP4-GGUF/blob/main/OpenSCAD-Code-Qwen3.5-Preview-NVFP4.mmproj-bf16.gguf
- llama.cpp: https://github.com/ggml-org/llama.cpp
