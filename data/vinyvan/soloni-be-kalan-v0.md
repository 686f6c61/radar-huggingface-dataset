# VinyVan/soloni-be-kalan-v0

## Resumen

`soloni-be-kalan-v0` es un modelo de reconocimiento automático del habla (ASR) especializado en bambara (`bm`), desarrollado por VinyVan y derivado mediante ajuste fino de `RobotsMali/soloni-114m-tdt-ctc-v2` en el marco del proyecto RobotsMali AI4D Lab. El modelo está orientado a materiales educativos y a lectura infantil, y se distribuye con la librería NVIDIA NeMo en un repositorio de 0,5 GB.

Se trata de un modelo Transformer híbrido FastConformer con decodificadores TDT (Token-and-Duration Transducer) y CTC entrenados conjuntamente, con 114 millones de parámetros. Incorpora downsampling convolucional separable en profundidad de 8x y soporta ambas estrategias de decodificación (TDT autorregresiva por defecto y CTC convolucional). El modelo está pensado para entornos de bajos recursos computacionales y lingüísticos, un caso habitual en lenguas africanas de baja representación como el bambara.

Su relevancia actual radica en que reduce drásticamente la tasa de error sobre voz infantil: según el autor, pasa de un WER base del 56 % a un 29 % (con resultados de hasta 7 % WER en texto narrativo fluido). No obstante, el propio autor advierte que se trata de un esfuerzo de investigación en curso, no de un modelo listo para producción sin validación adicional.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Hybrid FastConformer-TDT-CTC (Transformer con downsampling convolucional 8x y decodificadores TDT + CTC) |
| Parametros totales | 114M |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Bambara (`bm`) |
| Licencia | CC-BY-4.0 |
| Formato de pesos | Checkpoint NeMo (`.nemo`, compatible con PyTorch); audio de entrada en WAV 16 kHz mono |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Hybrid FastConformer-TDT-CTC. FastConformer es una variante optimizada de Conformer que aplica downsampling convolucional separable en profundidad de factor 8x sobre la entrada de audio. Sobre esa representación se entrenan conjuntamente dos decodificadores independientes: un decodificador TDT autorregresivo (rama por defecto), que predice de forma simultánea tokens y duraciones, y un decodificador convolucional optimizado con pérdida CTC.

El ajuste fino se realizó con NVIDIA NeMo 2.5.0 sobre el subconjunto expandido "Main + Duplicate" (45,6 horas) del dataset `RobotsMali/an-be-kalan-bench`. Se aplicó un mecanismo de early stopping con ventana de paciencia de 15 épocas sobre un conjunto de validación con la misma distribución del benchmark, y la convergencia se alcanzó en la época 20. La estrategia de aumento de datos omitió explícitamente el enmascaramiento espectral sintético (`SpecAugment=None`), partiendo de la hipótesis de que la variabilidad acústica natural de hablantes humanos actúa como regularizador superior en este dominio concreto. El autor indica que la alta densidad acústica de los datos evitó el colapso de vocabulario y el sobreajuste léxico típicos de corpus pequeños.

## Capacidades

- Transcripción de audio a texto en bambara (`bm`), con soporte para ficheros WAV de 16 kHz (el preprocesador remuestrea automáticamente si la entrada no está a 16 kHz).
- Decodificación dual: transcripción con TDT (autorregresiva) o CTC (convolucional), seleccionable mediante la configuración de NeMo.
- Funcionamiento optimizado para lectura infantil y materiales educativos en bambara.
- Rendimiento destacado en texto narrativo secuencial y fluido (hasta 7 % WER según el autor).
- Ajuste fino registrado con TDT y CTC mediante `EncDecHybridRNNTCTCBPEModel`.
- Capacidades de aumento de vocabulario y boosting de frases (key-phrase boosting) presentes en la configuración del decodificador, aunque con problemas de compatibilidad en versiones recientes de NeMo.
- No dispone de otras capacidades: no hay tool calling, razonamiento, visión, multimodalidad ni generación de texto libre; es exclusivamente un modelo ASR.
- No incorpora modo de pensamiento ni etiquetas think.

## Casos de uso

- Evaluación de la lectura infantil en bambara: el modelo transcribe grabaciones de niños leyendo y permite calcular métricas automáticas de fluidez y precisión lectora en programas educativos rurales, reduciendo el tiempo de corrección manual de maestros.
- Creación de subtítulos para materiales educativos en vídeo: los contenidos audiovisuales del proyecto GAIFE u otros programas escolares en bambara pueden subtitularse de forma automática para mejorar el acceso a la enseñanza.
- Análisis lingüístico de corpus escolares: transcripción masiva de grabaciones para construir bases de datos de habla infantil en bambara, útil para investigación en fonética y adquisición del lenguaje.
- Investigación en tecnologías del lenguaje para lenguas de bajos recursos: fuente de referencia para benchmarking de ASR en bambara dentro de RobotsMali AI4D Lab mediante el dataset `an-be-kalan-bench`.
- Aplicaciones educativas interactivas: integración de la transcripción por voz en aplicaciones de lectura guiada, permitiendo que el alumno lea en voz alta y reciba retroalimentación en tiempo real.
- Normalización de transcripciones para entrenamiento de modelos posteriores: las transcripciones ASR generadas sirven como pseudo-etiquetas o datos de formación para otros modelos de procesamiento del bambara (traducción automática, resúmenes, etc.).
- Prototipado con recursos limitados: al tener 114M de parámetros, puede desplegarse en GPU modesta o incluso CPU para pruebas de concepto en entornos sin infraestructura de alto rendimiento.

## Benchmarks y rendimiento

Resultados declarados por el autor en el model-index sobre el benchmark "An be kalan Children's Reading Benchmark" (`RobotsMali/an-be-kalan-bench`, split `test`, idioma `bm`):

| Metrica | Valor (%) | Verificado |
|---|---|---|
| Test WER | 22 | No |
| Test CER | 8 | No |

Datos adicionales aportados en la model card (no tabulados):

- WER en habla infantil (<10 años): reducido del 56 % al 29 % respecto a la línea base.
- WER en texto narrativo fluido/secuencial: hasta 7 %.

## Requisitos de hardware

- VRAM estimada: con 114M de parámetros en FP32 se requieren aproximadamente 0,5 GB para los pesos; con FP16 unos 0,25 GB. La VRAM total efectiva en inferencia depende del audio y del decodificador, pero previsiblemente puede ejecutarse por debajo de 1 GB.
- GPU recomendadas: cualquier GPU NVIDIA con soporte CUDA, incluso modelos consumer antiguos (GTX 1650, RTX 2060, RTX 3060, RTX 4090), así como A10, A100 o H100.
- Cabe en GPU consumer ampliamente; el único escollo podría ser la compatibilidad de CUDA Graphs en el decodificador TDT, que el autor recomienda desactivar si aparece el error `RuntimeError: CUDA error: invalid argument`.
- Opciones de despliegue: NVIDIA NeMo 2.5.0 (recomendado; versiones 2.7.x requieren un parche de configuración), Python 3.12 probado, y transcripción con `EncDecHybridRNNTCTCBPEModel.from_pretrained` / `ASRModel.from_pretrained`.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Idiomas | Contexto | WER | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| `VinyVan/soloni-be-kalan-v0` | 114M | bm | no disponible | 22 % (test) | CC-BY-4.0 | Hugging Face, 0 descargas |
| `RobotsMali/soloni-114m-tdt-ctc-v2` (modelo base) | 114M | bm | no disponible | no disponible | no disponible | Hugging Face |
| Otros modelos ASR en bambara | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de otros modelos comparables en la información proporcionada. La única referencia conocida es el modelo base `soloni-114m-tdt-ctc-v2`, del que `soloni-be-kalan-v0` es un ajuste fino especializado; se carece de cifras comparativas directas entre ambos.

## Limitaciones y advertencias

- Brecha de rendimiento en voz infantil temprana: aunque mejora el WER del 56 % al 29 % en habla de niños menores de 10 años, el perfil acústico infantil (voz poco formada, ritmo errático) sigue siendo un reto fuera de dominio frente a hablantes más mayores.
- Limitaciones estructurales en textos cortos y repetitivos: el modelo rinde peor ante secuencias breves con alta repetición y pocos tokens (como "Kuloriw" o "Jate"), donde los sesgos del modelo de lenguaje dominan.
- Esfuerzo de investigación en curso: la propia model card advierte de que se trata de un trabajo del RobotsMali AI4D Lab en evolución; no debe asumirse estabilidad para producción sin validación adicional.
- Riesgo de sobreajuste y sesgos: al estar especializado en materiales educativos infantiles de un proyecto concreto, el vocabulario y los dominios cubiertos son limitados.
- Riesgo de alucinación de transcripciones en audio ruidoso o fuera de dominio; no hay mecanismos de detección de confianza documentados.
- Restricciones de licencia: CC-BY-4.0 permite uso comercial pero exige atribución y compartición de derivados; conviene revisar atribución al proyecto RobotsMali AI4D Lab.
- Compatibilidad: con NeMo 2.7.x falla por el esquema estricto `key_phrase_items_list`; hay que aplicar el parche descrito en la model card o fijar NeMo 2.5.0.
- En el repositorio no se especifican resultados verificados de benchmarks (todos los resultados están marcados como no verificados), ni datos de cuantización, contexto o rendimiento.

## Enlaces

- [Hugging Face: VinyVan/soloni-be-kalan-v0](https://huggingface.co/VinyVan/soloni-be-kalan-v0)
- [Modelo base: RobotsMali/soloni-114m-tdt-ctc-v2](https://huggingface.co/RobotsMali/soloni-114m-tdt-ctc-v2)
- [Dataset: RobotsMali/an-be-kalan-bench](https://huggingface.co/datasets/RobotsMali/an-be-kalan-bench)
- [NVIDIA NeMo (GitHub)](https://github.com/NVIDIA/NeMo)
- [Issue de compatibilidad: NVIDIA-NeMo/Speech#15658](https://github.com/NVIDIA-NeMo/Speech/issues/15658)
