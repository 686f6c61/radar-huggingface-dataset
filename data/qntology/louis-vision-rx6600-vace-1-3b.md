# Qntology/louis-vision-rx6600-vace-1.3b

## Resumen

`Qntology/louis-vision-rx6600-vace-1.3b` es un paquete de pesos cuantizados y adaptadores LoRA orientado a la generación y edición de vídeo con los modelos Wan (Wan2.1 y Wan2.2) sobre hardware de consumo AMD. Lo publica el usuario Qntology como parte de su proyecto `louis-vision`, y su objetivo declarado es permitir ejecutar un pipeline de vídeo VACE (generación condicionada por vídeo, máscaras y referencia) en una tarjeta gráfica RX 6600 de 8 GB de VRAM bajo ROCm 7.2 (`gfx1032`).

El artefacto central es un GGUF de `Wan2.1-VACE-1.3B` de cuatro pasos, cuantizado a 7.210 bpw (1.8079 GiB, 1.264 tensores), destilado a partir de dos "profesores" de mayor tamaño: los submodelos high-noise y low-noise de `Wan2.2-VACE-Fun-A14B`. El paquete incluye además adaptadores LoRA ortogonales (O-LoRA) por fases y un conjunto de ficheros auxiliares (encoder de texto UMT5-XXL cuantizado, VAE, TAEW, LightVAE) para completar el stack de inferencia.

Es relevante porque demuestra una técnica de cuantización piramidal por fases (pyramid-quant) que reduce un modelo de vídeo de 34,7 GB BF16 a un GGUF de menos de 2 GB manteniendo métricas de reconstrucción razonables, y porque todo el pipeline se valida en una GPU de gama de entrada con ROCm, un escenario poco cubierto por las herramientas habituales de cuantización.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Modelo de difusión de vídeo Wan (Wan2.1-VACE-1.3B) con adaptadores LoRA absorbidos; pesos en formato GGUF y safetensors |
| Parametros totales | 5.680.910.336 (según safetensors del repo); el GGUF desplegado declara 1.941.290.080 bytes y 1.264 tensores |
| Parametros activos | no disponible (no es un modelo MoE) |
| Longitud de contexto | no disponible (modelo de vídeo; ventanas expresadas en frames: 33f, 17f) |
| Tipos de cuantizacion | GGUF con cuantización piramidal de 4 niveles y K-quant; 7.210 bpw para el modelo desplegado; 4.808 bpw para los profesores A14B; Q3_K_M para el encoder UMT5-XXL |
| Idiomas soportados | no disponible (el modelo opera sobre prompts de texto, idioma no especificado) |
| Licencia | qntology-dual-upstream-apache2-mit (los artefactos listados se declaran Apache-2.0) |
| Formato de pesos | GGUF, safetensors (sin Pickle: `.pt`/`.pth`/`.ckpt`/`.pkl` excluidos) |

## Arquitectura y entrenamiento

El modelo base es `Wan2.1-VACE-1.3B`, un modelo de difusión de vídeo de la familia Wan orientado a tareas VACE (generación y edición condicionada por vídeo, máscaras y referencia). Sobre él se aplica una destilación por fases desde los dos expertos de `Wan2.2-VACE-Fun-A14B` (high-noise y low-noise), cada uno de 34.675.325.000 bytes en BF16 y cuantizado a 4.808 bpw K-quant (10.419.583.232 y 10.419.583.200 bytes respectivamente). El proceso se organiza en cinco oleadas (waves) y cuatro niveles (tiers) que cubren `L1a`, `L3`, `L1b`, `L2 Face ROI` y `L4 Post-Hoc Edit`, con 120 clips de entrenamiento y 12 de validación por oleada.

La innovación técnica principal es la fusión de tres adaptadores LoRA ortogonales (high-noise, low-noise y shared) con bases de salida estrictamente ortogonales (`B_SF^T B_high ~ 0`, `B_SF^T B_low ~ 0`, `B_high^T B_low ~ 0`) y escalado de norma de Frobenius analíticamente igualado (`balance_shared_norms=True`, `0.5*high + 0.5*low` sobre los bloques VHA 28 y 29). Los 14 bloques VHA se absorben en F64 con `unmatched_lora_keys: []`. La cuantización piramidal se ejecuta con intercambio a disco (disk-swap) para poder usar los profesores de 34 GB en una GPU de 8 GB, y el GGUF resultante declara `0 B` de desperdicio por padding de superbloque y `content_read_verified: true`.

## Capacidades

- Generación de vídeo condicionada por texto y por referencia (VACE) a resoluciones de 416x240, 480x480 y 832x480, con 17 o 33 frames.
- Edición de vídeo post-hoc (`L4 Post-Hoc Edit`) sobre clips existentes.
- Control de identidad y oclusión (`L3 Occlusion/ID`) y refinado de rostro en región de interés (`L2 Face ROI`).
- Generación de extremidades y manos (`L1b Limbs/Hands`) con el experto low-noise.
- Generación guiada por alta frecuencia temporal (`L1a`, pasos t=1000 y 937) con el experto high-noise.
- Inferencia en cuatro pasos (4Step) gracias a la destilación.
- Compatibilidad con endpoints (tag `endpoints_compatible`).
- Soporte de ROCm en `gfx1032` (RX 6600) y activaciones F16 en `rocm:0`.
- No se documentan capacidades de tool calling, agentes, texto, audio ni multilingüismo.

## Casos de uso

- Generación de vídeo corto en estación de trabajo con GPU AMD de gama de entrada: el GGUF de 1.8 GiB y las activaciones F16 permiten ejecutar el pipeline completo en una RX 6600 de 8 GB bajo ROCm 7.2, sin necesidad de GPU de datacenter.
- Edición de clips existentes: el nivel `L4 Post-Hoc Edit` permite modificar secuencias ya renderizadas (por ejemplo, retoques de zona) manteniendo coherencia temporal, con un MSE de 0.2970 en validación.
- Refinado de rostros en vídeo: el nivel `L2 Face ROI` está entrenado específicamente para regiones faciales a 480x480x33f, útil en pipelines de postproducción que necesitan mejorar caras sin re-renderizar el clip completo.
- Corrección de manos y extremidades: el experto low-noise `L1b` aborda el problema clásico de artefactos en manos a 832x480x17f, adecuado para contenido con figuras humanas en movimiento.
- Sustitución o preservación de identidad con oclusión: el nivel `L3 Occlusion/ID` permite mantener la identidad de un sujeto cuando hay objetos que lo ocultan parcialmente, con coseno de 0.9811 en validación.
- Prototipado e investigación en cuantización de modelos de vídeo: los informes JSON incluidos (`wan22_dual_expert_24clip_val_report.json`, `pyramid_quant_report.json`) permiten reproducir y auditar el proceso de destilación y cuantización piramidal.
- Despliegue en entornos con requisitos estrictos de licencia: el paquete declara pureza comercial (sin CausVid CC-BY-NC-4.0, sin antelopev2, sin LTX-Video, sin AnimateDiff-Lightning, sin AnyFlow y sin Pickle), lo que facilita su uso en productos comerciales bajo Apache-2.0/MIT.

## Benchmarks y rendimiento

Validación held-out de 24 clips en RX 6600 (`all_finite: true`), comparando el GGUF desplegado frente a `Wan2.1-Base-SF.gguf`:

| Tier / regimen | Clips | Base+SF MSE | Desplegado MSE | Base+SF 5-Zone | Desplegado 5-Zone | Base+SF Cos | Desplegado Cos | Base+SF Seam L1 | Desplegado Seam L1 | High-Only MSE / Cos |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| L1a (High, t=1000,937, 416x240x33f) | 6 | 0.2678 | 0.1045 | 0.2486 | 0.0904 | 0.9062 | 0.9551 | 0.3240 | 0.2490 | 0.0321 / 0.9720 |
| L3 Occlusion/ID (High, 416x240x33f) | 6 | 0.2441 | 0.1102 | 0.2489 | 0.1014 | 0.9209 | 0.9811 | 0.2173 | 0.2348 | 0.0199 / 0.9936 |
| L1b Limbs/Hands (Low, t=833,625, 832x480x17f) | 4 | 0.3058 | 0.2299 | 0.2851 | 0.1708 | 0.8660 | 0.9048 | 0.4120 | 0.3439 | 0.3414 / 0.8698 |
| L2 Face ROI (Low, 480x480x33f) | 4 | 0.3953 | 0.2764 | 0.3227 | 0.2246 | 0.8130 | 0.8645 | 0.5292 | 0.4715 | 0.5082 / 0.8184 |
| L4 Post-Hoc Edit (Low, 832x480x33f) | 4 | 0.3557 | 0.2970 | 0.3183 | 0.2194 | 0.8272 | 0.8703 | 0.4314 | 0.3847 | 0.4158 / 0.8362 |
| Media ponderada 24 clips | 24 | 0.3041 | 0.1876 | 0.2787 | 0.1504 | 0.8745 | 0.9240 | 0.3641 | 0.3209 | 0.2239 / 0.9121 |

Mejoras globales sobre 24 clips (Base+SF -> GGUF final desplegado): MSE 0.3041 -> 0.1876 (-38,3 %); 5-Zone ROI MSE 0.2787 -> 0.1504 (-46,0 %); Face/Hands/Seam ROI MSE 0.2760 -> 0.1432 (-48,1 %); similitud coseno 0.8745 -> 0.9240 (+0,0495); Q-VDiT TMD KL 0.01587 -> 0.00805 (-49,3 %); Seam Spatial Grad L1 0.3641 -> 0.3209 (-11,8 %).

## Requisitos de hardware

- VRAM estimada: el GGUF desplegado ocupa 1.8079 GiB en disco; con activaciones F16 y el resto del stack (encoder UMT5-XXL Q3_K_M, VAE, TAEW, LightVAE) el conjunto está verificado en 8 GB de VRAM.
- GPU recomendadas: RX 6600 (8 GB, `gfx1032`, ROCm 7.2) es la plataforma de referencia verificada. No se documentan pruebas en A100, H100 ni RTX 4090.
- Cabe en GPU de consumo: sí, en RX 6600 de 8 GB; el límite práctico es la VRAM del stack completo, no solo el GGUF.
- Opciones de despliegue: el paquete está pensado para el proyecto `louis-vision`; el GGUF es compatible con runtimes GGUF (llama.cpp y similares) y el repo incluye tag `endpoints_compatible`. No se documenta soporte explícito de vLLM ni TGI (modelo de vídeo, no de texto).
- Latencia y throughput: no disponible. La model card no publica tiempos de inferencia por clip.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / resolucion | Rendimiento | Licencia | Disponibilidad |
| --- | --- | --- | --- | --- | --- |
| `Qntology/louis-vision-rx6600-vace-1.3b` | 5.680.910.336 (según safetensors); GGUF 1.941.290.080 B | 416x240, 480x480, 832x480; 17-33 frames | MSE 0.1876, cos 0.9240 (24 clips) | qntology-dual-upstream-apache2-mit | Hugging Face, 254 descargas |
| `Wan2.1-VACE-1.3B` (base) | no disponible | no disponible | Base+SF: MSE 0.3041, cos 0.8745 | Apache-2.0 (upstream) | Hugging Face |
| `Wan2.2-VACE-Fun-A14B` (profesor) | 34.675.325.000 B BF16 | no disponible | no disponible | no disponible | Hugging Face (`alibaba-pai`) |
| Alternativas de vídeo de 1.3B | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El paquete está verificado exclusivamente en RX 6600 con ROCm 7.2 (`gfx1032`); el comportamiento en otras GPU AMD o NVIDIA no está documentado.
- La validación se limita a 24 clips held-out en cinco regímenes concretos; no hay evaluación en dominios abiertos ni comparación con benchmarks estándar de vídeo (FVD, VBench, etc.).
- El modelo es de vídeo, no de texto: no soporta tool calling, agentes, razonamiento multi-paso ni capacidades multilingües documentadas.
- El campo "parámetros totales" del safetensors (5.680.910.336) no coincide con el tamaño del GGUF desplegado (1.941.290.080 bytes); conviene verificar qué artefacto se está cargando realmente.
- La licencia `qntology-dual-upstream-apache2-mit` es una licencia compuesta; los artefactos individuales se declaran Apache-2.0, pero el uso comercial debe revisarse contra el fichero `LICENSE` del repo.
- Riesgo de artefactos visuales en manos, rostros y costuras temporales, atenuado pero no eliminado por los niveles `L1b`, `L2` y `L4` (MSE de 0.2299, 0.2764 y 0.2970 respectivamente).
- El proceso de cuantización piramidal con disk-swap es sensible a la configuración de ROCm y al espacio en disco; la reproducibilidad depende de los informes JSON incluidos.
- No se documentan sesgos demográficos ni de contenido; al ser un modelo de vídeo generativo, existe riesgo de generar contenido no deseado o estereotipado.

## Enlaces

- Hugging Face: https://huggingface.co/Qntology/louis-vision-rx6600-vace-1.3b
- Proyecto `louis-vision`: https://github.com/Qntology/louis-vision
- GGUF desplegado: https://huggingface.co/Qntology/louis-vision-rx6600-vace-1.3b/blob/main/Wan2.1-VACE-1.3B-4Step-Pyramid.gguf
- Profesor high-noise: https://huggingface.co/alibaba-pai/Wan2.2-VACE-Fun-A14B
- Profesor low-noise: https://huggingface.co/alibaba-pai/Wan2.2-VACE-Fun-A14B
- Informe de validación: https://huggingface.co/Qntology/louis-vision-rx6600-vace-1.3b/blob/main/wan22_dual_expert_24clip_val_report.json
- Informe de cuantización: https://huggingface.co/Qntology/louis-vision-rx6600-vace-1.3b/blob/main/wan21_final_quant_report.json
