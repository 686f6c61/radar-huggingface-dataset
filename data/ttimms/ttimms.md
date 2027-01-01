# Ttimms/Ttimms

## Resumen

Ttimms es una cuenta de Hugging Face que actúa como repositorio de modelos cuantizados y podados por Tremayne Timms, un ingeniero junior de IA/ML con experiencia en inspección de calidad en Shield AI, General Motors y Tesla. El repositorio no contiene un modelo propio con arquitectura y entrenamiento definidos, sino una colección de variantes comprimidas de modelos de terceros (KAT-Coder-V2.5-Dev, Ornith-1.5-35B-A3B, Qwen3.5-4B) orientadas a ejecutarse en GPUs de consumo con 16 GB de VRAM.

La propuesta técnica se centra en dos técnicas: cuantización NVFP4 nativa de Blackwell (4 bits, tensores FP4 en SM120, servida con compressed-tensors y vLLM) y poda de expertos REAP (Router-weighted Expert Activation Pruning) al 50 %, que reduce de 256 a 128 expertos con renaturalización del router en los supervivientes. El objetivo declarado es ofrecer modelos MoE de 35-36B de parámetros totales que quepan en tarjetas de consumo sin un proceso de destilación adicional.

La relevancia actual radica en que las variantes publicadas incluyen conjuntos GGUF y checkpoints bf16 podados como fuente, de modo que otros puedan generar sus propias cuantizaciones (AWQ, EXL2, MLX). No obstante, la información disponible sobre el repositorio Ttimms/Ttimms en sí es mínima: no hay pipeline, licencia, idiomas ni métricas propias declaradas.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | no disponible |

## Arquitectura y entrenamiento

No se ha publicado información sobre la arquitectura del modelo Ttimms/Ttimms en la información disponible. La model card del repositorio describe el perfil profesional del autor y enumera otros modelos publicados en su cuenta (KAT-Coder-V2.5-Dev REAP-50 NVFP4A16, Ornith-1.5-35B-A3B REAP-50 NVFP4A16 y Bible-Assistant Qwen3.5-4B v3.2), pero no detalla parámetros, datos de entrenamiento, composición del dataset ni si hubo RLHF o DPO.

Las técnicas descritas en la card se refieren a esos otros repositorios: cuantización NVFP4 de 4 bits con tensores FP4 en SM120 servida mediante compressed-tensors y vLLM, y poda REAP al 50 % de expertos (256 a 128) con renaturalización del router. No hay evidencia de que esas técnicas se apliquen al checkpoint Ttimms/Ttimms.

## Capacidades

- No se han documentado capacidades específicas del modelo Ttimms/Ttimms.
- La model card no menciona generación de texto, razonamiento, código, matemáticas ni visión para este repositorio.
- No hay información sobre soporte de tool calling o function calling.
- No hay información sobre soporte de agentes o razonamiento multi-paso.
- No hay información sobre capacidades multilingües.
- No hay información sobre modos especiales (thinking, visión, audio).

## Casos de uso

- No disponible: la información proporcionada no describe capacidades funcionales del modelo Ttimms/Ttimms, por lo que no es posible identificar casos de uso concretos y realistas.
- No disponible: no se indica el dominio de aplicación ni el tipo de tarea que resuelve el repositorio.
- No disponible: no se especifica si el checkpoint es un modelo de lenguaje, un adaptador o un artefacto de otro tipo.
- No disponible: no hay datos de contexto, latencia ni idioma que permitan justificar un escenario de despliegue.
- No disponible: no se documenta compatibilidad con frameworks de inferencia para este repositorio.
- No disponible: no se publican ejemplos de uso ni demos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible.
- GPU recomendadas: no disponible.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: no disponible.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

No disponible: la información proporcionada no identifica la categoría ni el tamaño del modelo Ttimms/Ttimms, por lo que no es posible establecer comparaciones con alternativas.

## Limitaciones y advertencias

- No hay información sobre sesgos conocidos del modelo.
- No hay información sobre el riesgo de alucinación.
- No se especifican limitaciones de contexto ni de idioma.
- La licencia no está disponible, por lo que no puede confirmarse el uso comercial.
- El repositorio no tiene descargas ni likes registrados, y no declara pipeline ni idiomas; esto impide verificar su estado de producción.
- La model card describe el perfil profesional del autor y otros modelos de su cuenta, no las características técnicas de este checkpoint concreto.

## Enlaces

- [Hugging Face: Ttimms/Ttimms](https://huggingface.co/Ttimms/Ttimms)
- [GitHub del autor: t-timms](https://github.com/t-timms)
- [Portfolio del autor](https://t-timms.github.io)
- [KAT-Coder-V2.5-Dev REAP-50 NVFP4A16](https://huggingface.co/Ttimms/KAT-Coder-V2.5-Dev-REAP-50-NVFP4A16)
- [Ornith-1.5-35B-A3B REAP-50 NVFP4A16](https://huggingface.co/Ttimms/Ornith-1.5-35B-A3B-REAP-50-NVFP4A16)
- [Bible-Assistant Qwen3.5-4B v3.2](https://huggingface.co/Ttimms/Bible-Assistant-Qwen3.5-4B-v3.2)
