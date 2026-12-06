# vioJaSong/brain2img-reve-alljoined

## Resumen

Brain2img-reve-alljoined es un conjunto de pesos para recuperación cross-modal de imágenes a partir de señales EEG, desarrollado como proyecto de curso por tres autores (宋昱君, 江姝尚, 尹湘源) en la Facultad de Computación e Innovación en Inteligencia de la Universidad de Fudan. No es un modelo de lenguaje generativo, sino un adaptador especializado sobre el backbone REVE-Large (392M parámetros) que aprende a alinear representaciones electroencefalográficas con embeddings visuales DINOv2 para tareas de recuperación imagen-cerebro.

El repositorio publica cuatro checkpoints en fp32 con verificación SHA256: el Modelo A (DoRA + pérdida contrastiva suave sobre la galería completa), el Modelo B (LoRA + pérdida contrastiva agrupada), una media ponderada de ambos en espacio de parámetros y el checkpoint ancestro de ajuste completo de REVE-Large. Solo se entrenan 0,67 % de los parámetros (un readout mínimo de 45 pesos, DoRA r=8 en las 8 capas superiores de atención y una adaptación suave del patch embedding), lo que lo convierte en un ejemplo de adaptación eficiente de parámetros sobre un backbone congelado.

Su relevancia radica en la reproducibilidad: incluye el bundle de evaluación preprocesado del split de test held-out de Alljoined-1.6M (16.214 ventanas) y una galería DINOv2 de 16.740 imágenes, con comandos de descarga y evaluación que garantizan resultados bit-exact respecto a la tabla 4-2 del informe. La licencia Apache 2.0 facilita su reutilización en investigación de interfaces cerebro-computadora.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Backbone REVE-Large (transformer sobre señales EEG) con adaptadores DoRA/LoRA y readout lineal mínimo |
| Parámetros totales | 392M (backbone REVE-Large) |
| Parámetros activos | no disponible (no es MoE) |
| Parámetros entrenables | 0,67 % del total (45 pesos de readout + DoRA r=8 en top-8 capas + patch embedding) |
| Longitud de contexto | no disponible |
| Tipos de cuantización | no disponible (solo se publican pesos fp32 sin deriva de cuantización) |
| Idiomas soportados | no disponible (modelo no lingüístico) |
| Licencia | Apache 2.0 |
| Formato de pesos | `.pt` (PyTorch, fp32) con checksums SHA256 |
| Tamaño del repo | 2,5 GB |
| Modalidad de entrada | EEG (señales electroencefalográficas) |
| Modalidad de salida | Embedding alineado con espacio DINOv2 para recuperación de imágenes |

## Arquitectura y entrenamiento

El modelo parte de REVE-Large, un transformer preentrenado sobre señales EEG, que permanece congelado (123 tensores idénticos compartidos entre los cuatro checkpoints). Sobre él se aplican tres mecanismos de adaptación: un readout lineal mínimo de 45 pesos, adaptadores DoRA con rango 8 en las 8 capas superiores de atención y una adaptación suave del patch embedding. El Modelo A se entrena con una pérdida contrastiva suave Top-32 sobre la galería completa de 16.540 imágenes usando embeddings DINOv2 como objetivo. El Modelo B emplea LoRA con una pérdida contrastiva agrupada.

La contribución metodológica principal es el weight averaging en espacio de parámetros: la media `0.5·θA + 0.5·θB` combina ambos modelos en una única inferencia sin sobrecoste computacional. El bundle de evaluación incluye el split de test cross-subject × cross-image de Alljoined-1.6M (16.214 ventanas) y una galería de 16.740 imágenes DINOv2. Los pesos se distribuyen como deltas de 25 tensores (~198 MB) para los modelos B, media y ancestro, y como checkpoint completo standalone (1.567 MB) para el Modelo A.

## Capacidades

- Recuperación cross-modal imagen-cerebro: dado un segmento de EEG, recupera las imágenes correspondientes de una galería de 16.740 candidatas.
- Alineación de representaciones EEG con embeddings visuales DINOv2.
- Evaluación cross-subject: generaliza a sujetos no vistos durante el entrenamiento.
- Evaluación cross-image: generaliza a imágenes no vistas durante el entrenamiento.
- Adaptación eficiente de parámetros sobre backbone congelado (DoRA, LoRA, weight averaging).
- No soporta generación de texto, tool calling, agentes ni capacidades multilingües.
- No dispone de modo thinking, visión, audio ni otras capacidades generativas.

## Casos de uso

- Investigación en interfaces cerebro-computadora: servir como baseline reproducible para tareas de decodificación visual a partir de EEG, con split de test público y checksums verificables.
- Recuperación de imágenes a partir de actividad cerebral: en estudios de neurociencia cognitiva, identificar qué estímulos visuales evocan un patrón EEG concreto dentro de una galería controlada.
- Reproducción de resultados académicos: el bundle permite replicar bit-exact la tabla 4-2 del informe mediante `python -m src.inference --mode eval_report`, útil para revisión por pares y comparación de métodos.
- Benchmark de adaptación eficiente de parámetros: el contraste entre DoRA, LoRA y weight averaging sobre un mismo backbone congelado sirve para estudiar qué técnica rinde mejor en dominios de señal biomédica.
- Prototipado de sistemas de comunicación asistida: explorar la viabilidad de seleccionar imágenes mentales como canal de comunicación para pacientes con movilidad reducida, siempre en fase de investigación.
- Estudio de alineación cross-modal: analizar la calidad de los embeddings EEG-DINOv2 para entender qué información visual es decodificable desde la señal cerebral.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks numéricos en la información disponible. La model card referencia una tabla 4-2 del informe con métricas evaluadas sobre el split público de test de Alljoined-1.6M (cross-subject × cross-image), pero los valores concretos no se incluyen en el material proporcionado. El autor indica que la media ponderada presenta 0,0000 de diferencia MNR respecto al fp32 completo.

## Requisitos de hardware

- VRAM estimada: el checkpoint standalone del Modelo A ocupa 1.567 MB en fp32; la inferencia requiere espacio adicional para activaciones. Una GPU con 8-12 GB de VRAM debería ser suficiente para el Modelo A en fp32.
- Los deltas de 198 MB requieren cargar previamente el backbone congelado compartido, por lo que el consumo efectivo equivale al del Modelo A.
- GPU recomendadas: cualquier GPU con al menos 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4090, A100, H100). No se especifican requisitos mínimos oficiales.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU moderna con 8 GB o más.
- Opciones de despliegue: el repositorio proporciona un pipeline propio (`python -m src.inference`) con modos `download` y `eval_report`. No se menciona soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. La información proporcionada no incluye comparaciones con otros modelos de recuperación EEG-imagen ni con alternativas del mismo dominio.

## Limitaciones y advertencias

- Modelo de investigación académica: no está validado para uso clínico ni para producción en entornos reales de interfaz cerebro-computadora.
- Dominio restringido: solo procesa señales EEG y solo produce recuperación sobre una galería DINOv2 concreta; no es un modelo general.
- Evaluación limitada al split público de Alljoined-1.6M; el rendimiento en otros datasets o paradigmas experimentales no está documentado.
- El autor advierte que las métricas reportadas corresponden al split público de test, estrictamente distinto del leaderboard privado de competición online.
- Sin datos sobre sesgos demográficos, variabilidad entre sujetos fuera del conjunto evaluado ni robustez ante artefactos de señal.
- Riesgo de sobreajuste al protocolo experimental concreto (cross-subject × cross-image) del dataset Alljoined.
- Licencia Apache 2.0 permite uso comercial, pero la naturaleza experimental del modelo desaconseja aplicaciones comerciales sin validación adicional.
- No se publican datos sobre latencia, throughput ni comportamiento en despliegues de producción.

## Enlaces

- Hugging Face: https://huggingface.co/vioJaSong/brain2img-reve-alljoined
- No se han encontrado otros enlaces (papers, blogs, repos, demos) en la información disponible.
