# Palind/voxguard-weights

## Resumen

VoxGuard es un conjunto de pesos preentrenados para deteccion de audio profundo (audio deepfake) y anti-spoofing, publicado por el autor Palind como parte de un proyecto academico de la asignatura de reconocimiento de voz de la Universidad de Tongji. El repositorio agrupa cuatro modelos entrenados sobre ASVspoof 2019 Logical Access (LA) con semilla fija 42 y precision mixta BF16 sobre una NVIDIA A100-SXM4-80GB: `mfcc_lcnn`, `lfcc_lcnn`, `rawnet2` y `xlsr_aasist`.

La propuesta tecnica combina artefactos acusticos de alta frecuencia con representaciones auto-supervisadas del habla (Wav2Vec 2.0 XLS-R 300M) y clasificadores ligeros tipo LCNN o AASIST. El modelo mas ligero (`mfcc_lcnn` y `lfcc_lcnn`, 0,25 MB cada uno) y `rawnet2` (0,81 MB) se exportan a ONNX para inferencia compacta, mientras que `xlsr_aasist` (1204,45 MB) se distribuye solo como checkpoint PyTorch.

Es relevante porque ofrece una linea base reproducible y de licencia MIT para tareas de deteccion de voz sintetica, con metricas de EER publicadas en el conjunto de desarrollo de ASVspoof 2019 LA y verificacion de equivalencia numerica entre los checkpoints completos y los exportados a ONNX.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Cuatro variantes: MFCC + LCNN (MFM), LFCC (4-8 kHz lineal) + LCNN, RawNet2 end-to-end y Wav2Vec 2.0 (XLS-R 300M) + AASIST |
| Parametros totales | No disponible de forma explicita; tamanos de checkpoint: 0,25 MB (`mfcc_lcnn`), 0,25 MB (`lfcc_lcnn`), 0,81 MB (`rawnet2`), 1204,45 MB (`xlsr_aasist`) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible (modelo de clasificacion de audio, no generativo) |
| Tipos de cuantizacion | No disponible; exportacion ONNX en precision del entrenamiento (BF16 mixto en entrenamiento) |
| Idiomas soportados | No disponible (el dataset ASVspoof 2019 LA es en ingles, pero la tarea es deteccion de spoofing, no reconocimiento de idioma) |
| Licencia | MIT |
| Formato de pesos | PyTorch (`best.pth`) y ONNX (`model.onnx`) para tres variantes; solo PyTorch para `xlsr_aasist` |

## Arquitectura y entrenamiento

El repositorio contiene cuatro clasificadores binarios de autenticidad de audio. `mfcc_lcnn` y `lfcc_lcnn` usan caracteristicas espectrales (MFCC y LFCC en banda lineal de 4 a 8 kHz) alimentando una Light CNN con Max-Feature-Map. `rawnet2` opera directamente sobre la forma de onda con una red convolucional residual end-to-end. `xlsr_aasist` combina el backbone auto-supervisado Wav2Vec 2.0 XLS-R de 300M de parametros con el clasificador AASIST, que modela relaciones espectrales y temporales mediante atencion heterogenea.

Todos los modelos se entrenaron sobre ASVspoof 2019 Logical Access con 25.380 enunciados de entrenamiento y 24.844 de desarrollo, semilla fija 42 y precision mixta BF16 en una A100-SXM4-80GB. Los estados del optimizador se eliminaron para reducir el tamano de distribucion, con una diferencia maxima de logits de 0,0 verificada frente a los checkpoints completos de entrenamiento. Las exportaciones ONNX presentan errores absolutos maximos entre 1,43e-6 y 3,68e-4 segun la variante.

## Capacidades

- Clasificacion binaria de audio como real o sintetico (deteccion de deepfake de voz).
- Anti-spoofing para sistemas de verificacion de hablante (ASV).
- Extraccion de caracteristicas acusticas de alta frecuencia (LFCC 4-8 kHz) para detectar artefactos de sintesis.
- Backbone auto-supervisado multilingue subyacente en `xlsr_aasist` (XLS-R), aunque la tarea entrenada es deteccion de spoofing.
- Inferencia en CPU o GPU mediante ONNX Runtime para las tres variantes ligeras.
- No soporta generacion de texto, tool calling, agentes, vision ni audio generativo: es exclusivamente un clasificador.

## Casos de uso

- Verificacion de identidad por voz en banca telefonica: el modelo puede puntuar cada segmento de audio entrante y rechazar muestras sinteticas antes de pasar al sistema ASV, usando `lfcc_lcnn` por su EER de 0,0628 % en desarrollo.
- Moderacion de contenido en plataformas de audio: integracion en pipelines de subida para marcar voces clonadas, con `xlsr_aasist` como capa de alta precision cuando el coste computacional lo permite.
- Deteccion de fraude en llamadas: analisis en tiempo casi real con `rawnet2` (0,81 MB, ONNX) desplegado en el borde o en servidores ligeros.
- Evaluacion de sistemas TTS y voice cloning: uso del clasificador como metrica automatica de fidelidad o de deteccion durante el desarrollo de modelos generativos.
- Investigacion en anti-spoofing: linea base reproducible con semilla fija y checkpoints verificados para comparar nuevas arquitecturas sobre ASVspoof 2019 LA.
- Filtrado previo en datasets de habla: descarte automatico de grabaciones sinteticas antes de entrenar modelos de reconocimiento de voz.
- Auditoria forense de grabaciones: combinacion de las cuatro variantes para obtener un voto conjunto y reducir falsos positivos en peritajes.

## Benchmarks y rendimiento

Resultados publicados en el conjunto de desarrollo de ASVspoof 2019 LA (EER, menor es mejor):

| Modelo | Arquitectura | Mejor epoca | Dev EER (%) | Tamano `best.pth` | Exportacion ONNX |
|---|---|---|---|---|---|
| `mfcc_lcnn` | MFCC + LCNN (MFM) | 22 | 4,6555 | 0,25 MB | Si (`max_abs_err=8,58e-6`) |
| `lfcc_lcnn` | LFCC (4-8 kHz lineal) + LCNN | 16 | 0,0628 | 0,25 MB | Si (`max_abs_err=3,68e-4`) |
| `rawnet2` | RawNet2 end-to-end | 25 | 0,3140 | 0,81 MB | Si (`max_abs_err=1,43e-6`) |
| `xlsr_aasist` | Wav2Vec 2.0 (XLS-R 300M) + AASIST | 8 | 0,0179 | 1204,45 MB | No (solo PyTorch) |

No se han publicado resultados de benchmarks adicionales (por ejemplo, en el conjunto de evaluacion oficial de ASVspoof 2019 LA) en la informacion disponible.

## Requisitos de hardware

- `mfcc_lcnn`, `lfcc_lcnn` y `rawnet2`: inferencia en CPU viable; VRAM despreciable (menos de 1 GB) y ejecucion en GPU consumer sin problema.
- `xlsr_aasist`: backbone XLS-R 300M; se estima VRAM en torno a 1,5-3 GB en FP16/BF16 para inferencia por lotes pequenos, aunque no se proporciona una cifra oficial.
- GPU recomendadas: cualquiera consumer (RTX 3060 o superior) para las variantes ligeras; para `xlsr_aasist`, RTX 4090, A100 o H100 si se procesan lotes grandes.
- Opciones de despliegue: ONNX Runtime para las tres variantes exportadas; PyTorch para `xlsr_aasist`. No se mencionan integraciones con vLLM, llama.cpp, Ollama ni TGI (no aplican a un clasificador de audio).
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros / tamano | Contexto | Dev EER (%) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| VoxGuard `xlsr_aasist` | 1204,45 MB | No aplica | 0,0179 | MIT | Hugging Face + GitHub |
| VoxGuard `lfcc_lcnn` | 0,25 MB | No aplica | 0,0628 | MIT | Hugging Face + GitHub |
| VoxGuard `rawnet2` | 0,81 MB | No aplica | 0,3140 | MIT | Hugging Face + GitHub |
| AASIST original | No disponible | No aplica | No disponible | No disponible | Repositorio academico |
| RawNet2 original | No disponible | No aplica | No disponible | No disponible | Repositorio academico |

No se dispone de datos comparativos detallados de modelos alternativos en la informacion proporcionada; las arquitecturas AASIST y RawNet2 son referencias conocidas en la literatura de anti-spoofing, pero sus cifras exactas no se incluyen aqui.

## Limitaciones y advertencias

- Entrenado exclusivamente sobre ASVspoof 2019 Logical Access; el rendimiento puede degradarse frente a ataques de otro tipo (physical access, voice conversion, TTS modernos no presentes en el corpus).
- No se han publicado resultados en el conjunto de evaluacion oficial; las cifras de EER corresponden solo a desarrollo y pueden no generalizar.
- Es un proyecto academico de curso; no hay garantia de mantenimiento, soporte ni validacion en produccion.
- Riesgo de sesgo hacia las condiciones acusticas del dataset (ingles, grabaciones de calidad controlada); el comportamiento en otros idiomas o canales telefonicos reales no esta documentado.
- `xlsr_aasist` no tiene exportacion ONNX verificada, lo que limita su despliegue en entornos sin PyTorch.
- Aunque la licencia MIT permite uso comercial, la ausencia de evaluacion independiente desaconseja desplegarlo como unica defensa en sistemas criticos.
- Riesgo de falsos positivos en voces con procesado agresivo o codecs de baja calidad, que pueden confundirse con artefactos de sintesis.

## Enlaces

- Hugging Face: https://huggingface.co/Palind/voxguard-weights
- Repositorio GitHub: https://github.com/Palind-Rome/voxguard
- Dataset de referencia: ASVspoof 2019 Logical Access (no se proporciona URL en la informacion disponible)
