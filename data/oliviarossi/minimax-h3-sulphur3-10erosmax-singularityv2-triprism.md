# OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism

## Resumen

Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism es un modelo de difusion para generacion de video (text-to-video e image-to-video) publicado por el usuario OliviaRossi en Hugging Face. No es un modelo entrenado desde cero, sino un merge de tres checkpoints derivados de MiniMax-H3: Sulphur-3, 10Eros-Max 8stepTurbo y Singularity V2 (ref2va), combinados mediante una receta propietaria denominada Tri-PRISM (Spectral Denoise, SLERP hipersferico a tres bandas, mediacion de conflictos de signo y reanclaje de magnitud por filas).

Sobre esa base se han horneado secuencialmente tres LoRAs (DMAD a 0.85, PDMD 4NFE a 0.333 y MMH3-RealismSlider a 1.5), orientados a reducir el numero de pasos de muestreo y ajustar el realismo. El resultado se distribuye en dos variantes: BF16 podado para ComfyUI y una version INT8 ConvRot nativa de ComfyUI con 200 linears de bloque cuantizados y un error relativo L2 medio del 0.936%.

Su relevancia es practica: empaqueta en un unico archivo de difusion (61.4 GB de repo) una configuracion lista para inferencia acelerada en ComfyUI, con soporte de cuantizacion INT8 integrada que reduce el coste de VRAM sin requerir nodos externos.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusion para video (base MiniMax-H3); detalles internos no disponibles |
| Parametros totales | No disponible (el checkpoint Singularity V2 de origen pesa 66.28 GB en BF16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | BF16 (FP32 en proyecciones AdaLN rank-8) e INT8 ConvRot (`int8_tensorwise`, `convrot_groupsize=256`) |
| Idiomas soportados | No disponible |
| Licencia | MiniMax H3 Community License (hereda licencias de modelos y LoRAs upstream) |
| Formato de pesos | safetensors (dos archivos: BF16 podado e INT8 ConvRot) |

## Arquitectura y entrenamiento

El modelo parte de MiniMax-H3, un modelo de difusion para generacion de video, y aplica un merge a tres bandas con la receta Tri-PRISM: denoising espectral, SLERP hipersferico de tres vias, mediacion de conflictos de signo entre tensores y reanclaje de magnitud por filas. El checkpoint Singularity V2 (ref2va, 66.28 GB en BF16) se pliega en una base AdaLN compartida de rango 8 con la curva `canonical_t1`, lo que permite reducir el tamano del modelo fusionado manteniendo las proyecciones AdaLN en FP32.

Posteriormente se hornean de forma secuencial tres LoRAs: DMAD (critic completo, 8 pasos) a peso 0.85, PDMD 4NFE v6 a peso 0.333 y MMH3-RealismSlider V1 a peso 1.5. No se dispone de informacion sobre el dataset de entrenamiento original de MiniMax-H3, el numero de tokens, ni si hubo etapas de RLHF o DPO; esos datos corresponden al modelo base y no se detallan en la model card del merge.

## Capacidades

- Generacion de video a partir de texto (text-to-video).
- Generacion de video a partir de imagen (image-to-video), pipeline declarado en Hugging Face.
- Inferencia acelerada en pocos pasos gracias a los LoRAs DMAD y PDMD 4NFE horneados (orientados a 4-8 pasos).
- Ajuste de realismo mediante el LoRA RealismSlider integrado.
- Carga nativa en ComfyUI mediante el nodo Load Diffusion Model (UNETLoader), con soporte de INT8 ConvRot en ComfyUI >= v0.27.0.
- No se documentan capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni soporte multilingue.

## Casos de uso

- Prototipado rapido de video generativo en ComfyUI: el archivo BF16 podado se coloca en `ComfyUI/models/diffusion_models/` y se carga con UNETLoader, permitiendo generar clips sin montar pipelines de difusion personalizados.
- Generacion image-to-video para animar fotografias o ilustraciones: el pipeline declarado es image-to-video, adecuado para dar movimiento a assets estaticos en flujos de marketing o contenido para redes.
- Iteracion con pocos pasos en equipos con VRAM limitada: la variante INT8 ConvRot reduce el peso del modelo y permite ejecutar el pipeline en GPUs de gama alta de consumo con ComfyUI >= v0.27.0.
- Exploracion de merges y tecnicas de fusion de modelos: el `merge_report.json` incluido expone telemetria por capa del merge Tri-PRISM y de la cuantizacion, util para investigadores que estudian tecnicas de model merging.
- Generacion de video de referencia estilistica (ref2va): al incorporar Singularity V2 (ref2va) en el merge, el modelo hereda capacidad de referencia visual para guiar el estilo del video generado.
- Evaluacion comparativa de LoRAs de aceleracion: al llevar DMAD y PDMD horneados con pesos conocidos, sirve como punto de partida reproducible para comparar configuraciones de pasos y realismo en un mismo checkpoint.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La unica metrica cuantitativa reportada es el error relativo L2 medio del 0.936% para la cuantizacion INT8 ConvRot sobre 200 linears de bloque.

## Requisitos de hardware

- VRAM estimada: no disponible de forma explicita. Como referencia, el repo ocupa 61.4 GB y el checkpoint Singularity V2 de origen pesa 66.28 GB en BF16; la variante BF16 podada y la INT8 ConvRot reducen ese peso, pero no se publican cifras exactas de VRAM en inferencia.
- GPU recomendadas: no disponibles. Por tamano del checkpoint, el BF16 completo requiere GPUs de datacenter (A100 80 GB, H100 80 GB) o configuraciones multi-GPU; la variante INT8 ConvRot esta pensada para reducir ese requisito.
- GPU de consumo: no se confirma compatibilidad con RTX 4090 u otras consumer GPU; la cuantizacion INT8 sugiere que el objetivo es acercar el modelo a hardware de gama alta de consumo, pero no hay datos verificados.
- Despliegue: ComfyUI >= v0.27.0 con el nodo UNETLoader (Load Diffusion Model) para ambos archivos; la variante INT8 ConvRot requiere esa version para el soporte nativo de INT8 ConvRot.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism | No disponible (repo 61.4 GB) | No disponible | Sin benchmarks publicados | MiniMax H3 Community License | Hugging Face (OliviaRossi) |
| MiniMaxAI/MiniMax-H3 (base) | No disponible | No disponible | No disponible | MiniMax H3 Community License | Hugging Face |
| SulphurAI/Sulphur-3 | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| TenStrip/10Eros-Max | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| WarmBloodAban/Minimax-h3_Singularity | No disponible (checkpoint 66.28 GB BF16) | No disponible | No disponible | No disponible | Hugging Face |

Los modelos comparables directos son los propios componentes del merge, todos derivados de MiniMax-H3. No se dispone de datos de benchmarks ni de especificaciones detalladas de esos modelos en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; no hay documentacion sobre sesgos del modelo base ni del merge.
- Riesgo de alucinacion: aplicable a la generacion de video (artefactos, incoherencias temporales), pero no se documenta ningun analisis especifico.
- Limitaciones de contexto o idioma: no se especifican idiomas soportados ni longitud de contexto; la model card no incluye prompts de ejemplo ni limites de duracion de video.
- Restricciones de licencia: hereda la MiniMax H3 Community License y las licencias de los modelos y LoRAs upstream (Sulphur-3, 10Eros-Max, Singularity, DMAD, PDMD, RealismSlider). Es necesario revisar cada licencia upstream antes de uso comercial; la licencia "other" de Hugging Face no implica permisos automaticos.
- Caveat de produccion: el modelo es un merge experimental con 0 descargas y 47 likes en el momento de la consulta; no hay validacion externa ni benchmarks. La variante INT8 ConvRot requiere ComfyUI >= v0.27.0 y el soporte nativo de INT8 ConvRot, por lo que versiones anteriores no cargaran el archivo correctamente.
- El archivo `merge_report.json` es la unica fuente de telemetria del merge; sin el no es posible auditar los pesos aplicados en cada capa.

## Enlaces

- Hugging Face: https://huggingface.co/OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism
- Modelo base MiniMax-H3: https://huggingface.co/MiniMaxAI/MiniMax-H3
- Sulphur-3: https://huggingface.co/SulphurAI/Sulphur-3
- 10Eros-Max: https://huggingface.co/TenStrip/10Eros-Max
- Singularity: https://huggingface.co/WarmBloodAban/Minimax-h3_Singularity
- LoRA DMAD: https://huggingface.co/ZhengmingYu/DMAD
- LoRA PDMD 4NFE: https://huggingface.co/Iwannapose/minimax_h3_pdmd_4nfe_comfyui
- Video de muestra: https://huggingface.co/OliviaRossi/Minimax-H3-Sulphur3-10Erosmax-SingularityV2-TriPrism/resolve/main/SkinSample.mp4
