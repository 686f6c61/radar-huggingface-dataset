# ZhangYA9989/AtomWeaver-V5-Ultra

## Resumen

AtomWeaver V5-Ultra es un modelo fundacional visual guiado por fisica para microscopia electronica de materiales, desarrollado por ZhangYA9989. Combina un prior visual ResNet34 preentrenado de forma auto-supervisada sobre 14.506 micrografias verificadas (con cero solapamiento SHA-256 respecto a los conjuntos de evaluacion) con un sensor fisico de dispersion electronica de 12 dimensiones sin parametros (`EMPhysicsSensor12D`) y un bloque MoE de 4 expertos con enrutamiento por fisica (`PRMoEBlock`).

El modelo aborda tareas transversales entre modalidades e instrumentos: eliminacion de ruido en HRTEM, restauracion de PACBED en 4D-STEM, segmentacion de catalizadores y localizacion atomica en HAADF-STEM. Su relevancia radica en que un unico backbone con enrutamiento fisico compite con baselines especializados por tarea, con una tasa de no inferioridad o victoria del 91,4% en 93 benchmarks de igual presupuesto que cubren 6 modalidades de imagen y 6 paradigmas de tarea.

El repositorio ocupa 0,5 GB e incluye el encoder congelado y cuatro checkpoints de tarea congelados. La licencia es MIT y la libreria es PyTorch.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | ResNet34 SSL como encoder visual + sensor fisico de dispersion electronica 12D + bloque MoE de 4 expertos con enrutamiento fisico |
| Parametros totales | no disponible |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible (modelo de vision, no de texto) |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible (modelo de vision, no de texto) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`.pt`) |

## Arquitectura y entrenamiento

El encoder es un ResNet34 preentrenado de forma auto-supervisada mediante una combinacion de Conv-SimMIM y eliminacion de ruido multi-dosis sobre 14.506 parches de micrografias. El preentrenamiento esta aislado por procedencia: el autor declara cero solapamiento SHA-256 entre el conjunto de preentrenamiento y todas las tareas de evaluacion.

Sobre el encoder se anaden dos componentes: un sensor fisico de 12 dimensiones sin parametros (`EMPhysicsSensor12D`) que inyecta informacion de dispersion electronica, y un bloque MoE con cuatro expertos en paralelo con enrutamiento guiado por fisica: E0 (experto nulo identidad, que evita transferencia negativa cuando la representacion base ya es optima), E1 (experto local nitido, con convolucion depthwise-pointwise 3x3 sin dilatacion para preservar picos de columnas atomicas y bordes de fase), E2 (experto de contexto meso y paso bajo, con dilataciones d en {1,2,4} y acondicionamiento gaussiano con puerta de ruido) y E3 (experto de cuña de Fourier polar, con descriptor espectral FFT 2D 8x8 en coordenadas polares r, theta para capturar picos de Bragg y anisotropia cristalina). No se especifica el numero de tokens de entrenamiento ni si se empleo RLHF o DPO.

## Capacidades

- Eliminacion de ruido en imagenes HRTEM (tarea BM180, sistema Pt/CeO2).
- Restauracion de patrones PACBED en 4D-STEM (tarea BM070).
- Segmentacion semantica de 3 clases en catalizadores Pt/Al2O3 (tarea BM204).
- Localizacion atomica en HAADF-STEM sobre multiples cristales (tarea BM007).
- Inferencia zero-shot mediante la API `load_task_model` y `run_task_inference`.
- Enrutamiento de expertos interpretable: expone `expert_routing_probs` por inferencia.
- Regresion fisica y procesamiento EELS segun los benchmarks declarados por el autor.
- Cobertura de 6 modalidades de imagen y 6 paradigmas de tarea en los 93 benchmarks reportados.
- No se indica soporte de tool calling, agentes, razonamiento multi-paso ni capacidades multilingues (es un modelo de vision).

## Casos de uso

- Eliminacion de ruido en HRTEM de laboratorio: aplicar el checkpoint `bm180_hrtem_denoise.pt` a micrografias de baja dosis para recuperar relacion senal-ruido, pasando de 18,24 dB a 31,86 dB segun el autor.
- Restauracion de PACBED en 4D-STEM: usar `bm070_pacbed_restore.pt` para reconstruir patrones PACBED degradados (17,35 dB a 27,02 dB) antes de ajustar modelos de espesor o simetria cristalina.
- Segmentacion de fases en catalizadores: aplicar `bm204_catalyst_seg.pt` sobre imagenes de Pt/Al2O3 para obtener mascaras de 3 clases con mIoU 0,804 y cuantificar cobertura de fase.
- Localizacion atomica automatizada: emplear `bm007_atomic_loc.pt` sobre HAADF-STEM para detectar columnas atomicas (91 columnas con F1 = 0,99 en el benchmark reportado) y alimentar analisis de defectos o distorsiones.
- Pipeline de caracterizacion de materiales en produccion: integrar el encoder congelado y los checkpoints de tarea en un flujo de analisis por lotes que procese micrografias de distintos instrumentos (STEM, HRTEM, 4D-STEM) con un unico backbone.
- Analisis de regresion fisica y EELS: usar el modelo como extractor de caracteristicas para tareas de regresion fisica y espectroscopia EELS, donde el autor reporta liderazgo del 100% en los benchmarks evaluados.
- Investigacion reproducible: el checkpoint SSL aislado por procedencia permite experimentos de transferencia con garantia de no contaminacion respecto a los conjuntos de evaluacion.

## Benchmarks y rendimiento

| Checkpoint | Benchmark | Tarea / Modalidad | Metrica reportada |
|---|---|---|---|
| `encoder/atomweaver_v5_pro_em_ssl.pt` | Pretrained SSL | Conv-SimMIM + denoising multi-dosis (14.506 parches) | Encoder fundacional |
| `checkpoints/bm180_hrtem_denoise.pt` | BM180 | Denoising HRTEM (Pt/CeO2) | 18,24 dB a 31,86 dB (+13,6 dB) |
| `checkpoints/bm070_pacbed_restore.pt` | BM070 | Restauracion PACBED 4D-STEM | 17,35 dB a 27,02 dB (+9,7 dB) |
| `checkpoints/bm204_catalyst_seg.pt` | BM204 | Segmentacion de catalizador 3 clases (Pt/Al2O3) | mIoU 0,804 (99,4% pixel match) |
| `checkpoints/bm007_atomic_loc.pt` | BM007 | Localizacion atomica HAADF-STEM multicristal | 91 columnas atomicas, F1 = 0,99 |

El autor declara ademas una tasa de no inferioridad o victoria del 91,4% frente a baselines especializados por tarea en 93 benchmarks de igual presupuesto, y un 100,0% de liderazgo en 4D-STEM, EELS, localizacion atomica y regresion fisica. No se proporcionan las tablas completas de los 93 benchmarks ni los nombres de los baselines comparados.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; el repositorio completo ocupa 0,5 GB en disco y el encoder es un ResNet34, por lo que la huella de inferencia es pequena.
- GPU recomendadas: no especificadas. Un modelo de vision de este tamano es ejecutable en GPU consumer (RTX 3060, RTX 4090) y probablemente en CPU para imagenes de 256x256.
- Cabe en GPU consumer: si, segun el tamano del repo (0,5 GB) y la arquitectura ResNet34.
- Opciones de despliegue: PyTorch con la API `atomweaver` (`load_task_model`, `run_task_inference`); el autor menciona un Colab de un clic en el repositorio de GitHub. No se indican vLLM, llama.cpp, Ollama ni TGI (no aplican a este tipo de modelo).
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No se proporcionan baselines concretos con nombre en la informacion disponible. El autor menciona comparaciones frente a "baselines especializados por tarea" en 93 benchmarks, pero no lista los modelos ni sus metricas. Por tanto, la comparativa con alternativas concretas (por ejemplo, otros modelos fundacionales de microscopia electronica) figura como no disponible.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; el preentrenamiento se limita a 14.506 micrografias verificadas, lo que puede introducir sesgo hacia las modalidades e instrumentos representados.
- Riesgo de alucinacion: en tareas de segmentacion y localizacion puede generar detecciones o mascaras erroneas; el autor reporta 99,4% de coincidencia de pixel en BM204, pero no se documentan tasas de error fuera de los benchmarks.
- Limitaciones de contexto o idioma: es un modelo de vision, sin capacidades de texto ni multilingues.
- Restricciones de licencia: MIT, permite uso comercial con atribucion; no se documentan restricciones adicionales.
- Caveats para produccion: no se especifican requisitos de preprocesado, normalizacion ni calibracion de intensidad; no hay datos de latencia ni de robustez fuera de dominio; el repositorio tiene 0 descargas y 0 likes, lo que indica ausencia de validacion independiente por la comunidad. Los checkpoints de tarea estan congelados y el encoder SSL esta aislado por procedencia respecto a los benchmarks, pero no se detalla el protocolo de evaluacion completo.

## Enlaces

- Hugging Face: https://huggingface.co/ZhangYA9989/AtomWeaver-V5-Ultra
- Dataset OpenEM: https://huggingface.co/datasets/ZhangYA9989/AtomWeaver-OpenEM
- GitHub: https://github.com/YonganZhang/AtomWeaver
- Portal del proyecto: https://yonganzhang.github.io/AtomWeaver/
