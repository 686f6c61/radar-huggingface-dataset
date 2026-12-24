# WaveCut/Qwen3.6-35B-A3B-NVFP4-NInfer-all

## Resumen

Qwen3.6-35B-A3B-NVFP4-NInfer-all es un artefacto cuantizado en formato `.ninfer` (v3) del modelo Qwen3.6-35B-A3B, publicado por el usuario WaveCut para su fork NInfer-all del motor de inferencia NInfer. Se trata de un modelo MoE (Mixture of Experts) multimodal con capacidades de imagen-a-texto, cuyos expertos enrutados y compartido se han tomado del checkpoint NVFP4 de RedHatAI sin recuantizar, mientras que las proyecciones de atención y GDN se cuantizan a Q8 y el router, normas y controles permanecen en BF16.

La relevancia de este artefacto es fundamentalmente de despliegue: empaqueta en un único fichero de 22,6 GB (21,04 GiB, con 19,13 GiB de pesos de texto residentes) todas las componentes necesarias para ejecutar el modelo con ventana completa de 262.144 tokens, incluyendo torre de visión, cabecera MTP, borrador DFlash2 de decodificación especulativa y cabecera de propuestas Q4. El objetivo es aprovechar los tensor cores FP4 de las GPU Blackwell (`sm_120a`, RTX 50 series y RTX PRO 6000 Blackwell) mediante prefill W4A4 sobre los bancos de expertos NVFP4.

No está pensado para uso generalista con herramientas estándar: requiere NInfer-all (rama `master` de `iamwavecut/ninfer-all`) compilado para `120a` o la imagen Docker `ghcr.io/iamwavecut/ninfer-all:cuda13.4`. El modelo base es Qwen3.6-35B-A3B y la licencia declarada es Apache 2.0.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE multimodal (transformer + GDN) con 40 capas; 10 de atencion y 30 de GDN; 256 expertos enrutados por capa mas experto compartido |
| Parametros totales | No disponible de forma explicita en la model card; el nombre del base indica 35B totales |
| Parametros activos | No disponible de forma explicita en la model card; el nombre del base indica 3B activos (sufijo A3B) |
| Longitud de contexto | 262.144 tokens |
| Tipos de cuantizacion | NVFP4 (expertos enrutados y compartido, con escala FP8 por cada 16 pesos y divisor FP32); Q8 por grupos de 32 (proyecciones de atencion y GDN, token table, cabecera MTP); Q6 por grupos de 64 (output head); Q4 (cabecera de propuestas, 131.072 tokens mas frecuentes); Q4/Q5 groupwise y Q8 merger para torre de vision; BF16 (router, score de experto compartido, controles A/B de GDN, normas, convolucion); FP32 (`A_log`, `dt_bias`) |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | `.ninfer` (un unico fichero de 22.586.296.580 bytes) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3.6-35B-A3B, un MoE con 256 expertos enrutados por capa mas un experto compartido que, segun la model card, se distribuye en 40 capas: 10 capas de atencion y 30 capas de GDN (atención con compuerta no-lineal). Sobre esa base, este artefacto aplica cuantizacion NVFP4 a los bancos de expertos tomando exactamente los pesos del checkpoint `RedHatAI/Qwen3.6-35B-A3B-NVFP4` sin recuantizar, con codigos FP4, una escala FP8 por cada 16 pesos y un divisor FP32 por matriz apilada. Las proyecciones de atencion y GDN se cuantizan a Q8 por grupos de 32 desde la base BF16, mientras que router, controles y normas se conservan en BF16 (con `A_log` y `dt_bias` en FP32).

El artefacto incorpora ademas dos componentes de aceleracion de la inferencia. Por un lado, una cabecera MTP (multi-token prediction) cuantizada a Q8, incluidos sus expertos, derivada del modelo base. Por otro, el borrador DFlash2 de incoai (`incoai/Qwen3.6-35B-A3B-DFlash2`), compuesto por seis capas de ventana deslizante de anchura 2.048 que generan propuestas a partir de los estados ocultos del modelo; sus proyecciones son Q8 por grupos de 32 y sus convoluciones, selector y normas son BF16. La cabecera de propuestas reutiliza las filas del output head correspondientes a los 131.072 tokens mas frecuentes del ranking de NInfer, en Q4. La torre de vision se integra en Q4/Q5 groupwise con merger Q8 y patch embedding Q6. La model card no documenta datos de entrenamiento, tokens vistos, composicion del dataset ni procesos de RLHF o DPO.

## Capacidades

- Generacion de texto en modelos MoE con enrutamiento denso por token.
- Procesamiento de imagen-a-texto (pipeline declarado `image-text-to-text`), gracias a la torre de vision cuantizada integrada.
- Ventana de contexto de 262.144 tokens, adecuada para documentos largos y conversaciones extensas.
- Decodificacion especulativa mediante el borrador DFlash2 incluido en el mismo fichero.
- Prediccion multi-token (MTP) para acelerar la generacion.
- Soporte de chat template propietario `qwen3_6.jinja` fijado por NInfer.
- Capacidades de vision, texto y multimodalidad combinadas en un unico artefacto.
- No se detalla en la informacion disponible si el modelo soporta tool calling, function calling, agentes o modo de razonamiento explicito; estas capacidades heredadas del base Qwen3.6-35B-A3B no aparecen documentadas en la model card proporcionada.

## Casos de uso

- Inferencia de altisima longitud de contexto en trabajo documental: los 262.144 tokens de ventana permiten mantener contratos, expedientes o bases de codigo completas en una sola peticion sin trocear, algo util para analisis juridico o auditoria de codigo.
- Procesado multimodal en produccion: la torre de vision en Q4/Q5 permite alimentar imagenes junto a texto, por ejemplo para extraer informacion estructurada de capturas, planos o diagramas tecnicos.
- Despliegue en estaciones de trabajo con RTX 5090 o RTX PRO 6000 Blackwell: al estar empaquetado en un unico `.ninfer`, la carga y distribucion entre las cuantizaciones optimas es inmediata, sin gestionar multiples ficheros.
- Aceleracion de generacion mediante decodificacion especulativa: el borrador DFlash2 incluido reduce el numero de pasos por token en tareas de generacion larga, como resumenes o redaccion extensa, usando los estados ocultos del propio modelo.
- Aplicaciones de chat de larga duracion: sesiones multi-turno prolongadas con contexto acumulado de decenas de miles de tokens, aprovechando la ventana completa y el chat template integrado.
- Evaluacion comparativa de cuantizaciones NVFP4 en Blackwell: al compartir pesos NVFP4 con RedHatAI y cuantizar el resto a Q8 por grupos, este artefacto puede usarse como referencia para medir la perdida de calidad frente al BF16 base en tareas de razonamiento o generacion.
- Pipelines de investigacion que ya utilizan NInfer y quieren probar el motor con el modelo Qwen3.6-35B-A3B sin convertir desde cero: la propia model card documenta el comando de conversion y el tiempo aproximado (unos cuatro minutos en CPU con `--device cpu`).

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- GPU Blackwell obligatoria: el artefacto usa prefill W4A4 sobre tensor cores FP4, por lo que necesita una GPU `sm_120a` (RTX 50 series o RTX PRO 6000 Blackwell); las compilaciones `sm_80`, `sm_86` y `sm_89` rechazan los bancos.
- Tamano del fichero: 22.586.296.580 bytes (21,04 GiB); 19,13 GiB de pesos de texto residentes sin contar vision y borradores. No hay un desglose publicado de cuanta VRAM adicional se consume en ejecucion.
- Driver: rama CUDA 13, version 580 o superior, junto al NVIDIA Container Toolkit para la imagen Docker.
- Motor: NInfer-all (rama `master` de `iamwavecut/ninfer-all`) en commits recientes; a partir del commit `a00d1636` los bancos funcional; en commits anteriores requieren `-DNINFER_SM120_NATIVE=ON`. El NInfer upstream no soporta este artefacto.
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all:cuda13.4` para GPUs modernas y `cuda12.9` para Pascal y Volta (aunque estas ultimas no pueden ejecutar los bancos NVFP4).
- Opciones de despliegue: NInfer-all desde sus releases, la imagen Docker mencionada, o conversion directa con `tools.convert` en CPU.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros (total / activos) | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| WaveCut/Qwen3.6-35B-A3B-NVFP4-NInfer-all | 35B / 3B (segun nombre del base; no confirmado en la card) | 262.144 | Apache 2.0 | Hugging Face, solo ejecutable en NInfer-all sobre GPU Blackwell |
| RedHatAI/Qwen3.6-35B-A3B-NVFP4 | No disponible | No disponible | No disponible | Hugging Face; es la fuente de los pesos NVFP4 de los expertos que este artefacto reutiliza |
| Qwen/Qwen3.6-35B-A3B | 35B / 3B (segun nombre) | No disponible | No disponible | Hugging Face; modelo base en BF16 usado para las cuantizaciones Q8, Q6 y BF16 |
| incoai/Qwen3.6-35B-A3B-DFlash2 | No disponible | No disponible | No disponible | Hugging Face; borrador especulativo incluido en este artefacto |

Los tres modelos comparables son componentes directos del proceso de conversion documentado en la model card, no alternativas independientes. No se dispone de datos de rendimiento comparativo en la informacion suministrada.

## Limitaciones y advertencias

- Solo funciona con NInfer-all, el fork de WaveCut; NInfer upstream no soporta este artefacto, lo que impide usar motores estandar como vLLM, llama.cpp, Ollama o TGI.
- Requiere GPU Blackwell `sm_120a` (RTX 50 series, RTX PRO 6000 Blackwell); no es ejecutable en Ampere (`sm_80`, `sm_86`) ni Ada (`sm_89`), y las compilaciones para esas arquitecturas rechazan explicitamente los bancos de expertos.
- La cuantizacion NVFP4 y Q8 introducen una perdida de precision respecto al modelo base BF16; no hay mediciones de calidad publicadas en la model card.
- La licencia del base es Apache 2.0, pero es responsabilidad del usuario verificar las condiciones de los componentes de terceros incluidos (checkpoint NVFP4 de RedHatAI, borrador DFlash2 de incoai) antes de uso comercial.
- Los tamanos exactos de parametros totales y activos no se confirman en la model card; solo aparecen en el nombre del modelo (`35B-A3B`).
- El modelo hereda sesgos y riesgo de alucinacion de Qwen3.6-35B-A3B; no se documenta en la card ninguna mitigacion especifica en el proceso de conversion.
- La model card no documenta idiomas soportados ni desempeno multilingue en esta cuantizacion concreta.
- El artefacto es de 21,04 GiB; cargar texto, vision, MTP y DFlash2 conjuntamente requiere margen de VRAM superior a esa cifra, no especificado.
- Los bancos NVFP4 solo se pueden ejecutar con compilaciones recientes de NInfer-all; versiones anteriores requieren flags adicionales (`-DNINFER_SM120_NATIVE=ON`), lo que complica el despliegue reproducible.
- La cuantizacion de la cabecera de propuestas (Q4) y del output head (Q6) pueden afectar a la precision de los tokens generados, especialmente en vocabularios tecnicos o multilingues; no hay mediciones publicadas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/WaveCut/Qwen3.6-35B-A3B-NVFP4-NInfer-all
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Checkpoint NVFP4 de origen de los expertos: https://huggingface.co/RedHatAI/Qwen3.6-35B-A3B-NVFP4
- Borrador DFlash2: https://huggingface.co/incoai/Qwen3.6-35B-A3B-DFlash2
- Fork NInfer-all (repositorio): https://github.com/iamwavecut/ninfer-all
- Releases de NInfer-all: https://github.com/iamwavecut/ninfer-all/releases/latest
- Commit de referencia de NInfer-all: https://github.com/iamwavecut/ninfer-all/commit/a00d1636
- Imagen Docker: `ghcr.io/iamwavecut/ninfer-all:cuda13.4` (y `cuda12.9` para Pascal/Volta)
- Motor NInfer upstream: https://github.com/Neroued/ninfer
- Contacto para patrocinio del autor: https://selit.ski/#contact
