# yyektin/MCFT-Net

## Resumen

MCFT-Net es un modelo de superresolución de vídeo con referencias dispersas (sparse-reference VSR) desarrollado por el usuario yyektin. A diferencia de los modelos VSR convencionales, no reconstruye el vídeo de alta resolución únicamente a partir del vídeo de baja resolución: requiere un pequeño presupuesto de fotogramas de alta resolución auténticos (anclas) que actúan como referencia. El modelo combina un operador determinista basado en física (MCFT v3) con una red neuronal convolucional residual compacta de solo 173.732 parámetros que refina la propuesta.

La arquitectura se apoya en estimación de movimiento mediante flujo óptico (OpenCV DIS, con soporte opcional para RAFT), transferencia de bandas de frecuencia sobre el canal de luminancia y una restricción de observación LR que proyecta la estimación HR de vuelta al espacio de baja resolución para evitar que el detalle de alta frecuencia contradiga la observación real. La red aprendida no sustituye al operador determinista, sino que aprende a corregirlo y a ponderar su fiabilidad.

El modelo es relevante en escenarios donde se dispone de un conjunto reducido de fotogramas HR de referencia (por ejemplo, capturas puntuales de alta calidad intercaladas en una secuencia) y se necesita reconstruir el resto de la secuencia con coherencia temporal. Su tamaño reducido y su naturaleza determinista lo hacen adecuado para pipelines de restauración de vídeo con requisitos de reproducibilidad. La licencia es MIT y los pesos se distribuyen en formato PyTorch.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Híbrida: operador determinista MCFT v3 (flujo óptico + transferencia de bandas de frecuencia) + CNN residual de refinamiento |
| Parámetros totales | 173.732 (solo la CNN de refinamiento; el operador determinista no tiene parámetros aprendidos) |
| Parámetros activos | No aplica (no es MoE) |
| Longitud de contexto | No aplica (modelo de visión, no de lenguaje) |
| Tipos de cuantización | No disponible |
| Idiomas soportados | No aplica (modelo de visión) |
| Licencia | MIT |
| Formato de pesos | PyTorch (checkpoint nativo, librería pytorch) |

## Arquitectura y entrenamiento

MCFT-Net se estructura en dos etapas. La primera es un operador determinista, MCFT v3, que para cada fotograma no ancla construye una base HR mediante upsampling bicúbico (o mediante un modelo SR externo como HAT, SwinIR, Real-ESRGAN, EDVR o BasicVSR++ en configuraciones "modern-base"), selecciona anclas HR cercanas según un manifiesto, estima el movimiento entre el fotograma actual y las anclas con flujo óptico DIS de OpenCV, proyecta las anclas compensando el movimiento con ponderación por confianza del flujo, transfiere bandas de frecuencia (baja, media y alta) desde las anclas deformadas hacia la base, aplica refinamiento de fase local y multiescala, y finalmente impone una restricción de observación LR que corrige la estimación HR si al reescalarla a LR no coincide con la entrada real.

La segunda etapa es MCFT-Net propiamente dicha: una CNN residual de arquitectura "confidence", anchura 32 y 6 bloques residuales, que recibe un tensor multicanal con la base, el candidato determinista, información de residuo, características de consistencia LR y características de distancia/confianza a las anclas, y predice una corrección acotada alrededor de la base y el candidato. El entrenamiento se realizó sobre los datasets `snah/REDS` y `bijijinc/vimeo-90k-mini`, con protocolo de degradación bicúbica pública de REDS (downsample `INTER_CUBIC`, escala x2) y un presupuesto de anclas del 10% de fotogramas HR auténticos con política de anclas uniforme. La evaluación primaria se realiza sobre fotogramas no ancla. No se especifica en la información disponible el número de tokens ni la composición exacta del dataset de entrenamiento, ni si se emplearon técnicas de RLHF o DPO (no aplicables a este tipo de modelo).

## Capacidades

- Superresolución de vídeo x2 con referencias dispersas: reconstruye todos los fotogramas HR a partir de un vídeo LR y un presupuesto reducido de fotogramas HR auténticos.
- Estimación de movimiento mediante flujo óptico denso (OpenCV DIS; soporte opcional de RAFT en el helper principal, no usado en el benchmark congelado).
- Transferencia de bandas de frecuencia sobre luminancia para inyectar detalle de alta frecuencia desde las anclas.
- Restricción de observación LR para garantizar consistencia entre la salida HR y la entrada LR real.
- Refinamiento aprendido con corrección acotada (no generación libre de imagen), lo que reduce el riesgo de alucinación de detalle.
- Compatibilidad con bases modernas (HAT, SwinIR, Real-ESRGAN, EDVR, BasicVSR++) como capa de refinamiento consciente de anclas, siempre que la red se entrene o ajuste con la misma familia de base usada en inferencia.
- Política de anclas configurable: uniforme (benchmark REDS) o adaptativa (demo BBB).

## Casos de uso

- Restauración de archivos audiovisuales con capturas HR puntuales: en digitalizaciones donde se dispone de algunos fotogramas de alta calidad (por ejemplo, escaneos directos de fotograma) y el resto procede de una copia de menor resolución, MCFT-Net reconstruye la secuencia completa usando esos fotogramas como anclas.
- Superresolución de vídeo de vigilancia con referencias periódicas: si el sistema captura ocasionalmente imágenes HR (por ejemplo, en modo ráfaga o con otro sensor), el modelo puede propagar ese detalle al resto de la secuencia a x2.
- Mejora de vídeo médico o científico con ground-truth parcial: en secuencias donde algunos fotogramas se adquieren a alta resolución, el modelo permite reconstruir el resto manteniendo la consistencia con la observación LR.
- Refinamiento sobre pipelines SR existentes: MCFT-Net puede actuar como capa de refinamiento consciente de anclas sobre la salida de HAT, SwinIR o BasicVSR++, mejorando la coherencia temporal sin sustituir el modelo base.
- Reproducción de vídeo en streaming con anclas precalculadas: si se dispone de un conjunto de fotogramas HR de referencia, el operador determinista permite reconstruir la secuencia de forma reproducible y auditable, lo que facilita la validación en producción.
- Investigación en VSR con referencias dispersas: el modelo sirve como baseline reproducible para estudiar el impacto del presupuesto de anclas, la política de selección y la combinación de operadores deterministas con refinamiento aprendido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card menciona una comparación con BasicVSR++ sobre fotogramas de validación de REDS (split no ancla, escala x2, degradación bicúbica, 10% de anclas uniformes), pero no se proporcionan cifras numéricas de PSNR, SSIM ni latencia en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. La CNN de refinamiento tiene solo 173.732 parámetros (menos de 1 MB en fp32), por lo que el cuello de botella es el operador determinista (flujo óptico DIS, transferencia de bandas y, opcionalmente, RAFT) y el almacenamiento del vídeo HR.
- GPU recomendadas: no disponible. Por el tamaño del componente aprendido, cualquier GPU consumer moderna (por ejemplo, RTX 3060 o superior) debería poder ejecutar la CNN; el coste real depende del operador determinista y del modelo SR base si se usa una configuración modern-base.
- Cabe en GPU consumer: sí, para la CNN de refinamiento; el operador determinista y los modelos SR base opcionales (HAT, SwinIR, Real-ESRGAN, BasicVSR++) tienen sus propios requisitos, no especificados.
- Opciones de despliegue: PyTorch nativo (librería declarada). No se mencionan integraciones con vLLM, llama.cpp, Ollama o TGI (no aplicables a un modelo de visión de este tipo).
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parámetros | Contexto / escala | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| MCFT-Net | VSR con referencias dispersas + refinamiento CNN | 173.732 (CNN) + operador determinista | x2, 10% anclas uniformes en REDS | MIT | Hugging Face (yyektin/MCFT-Net) |
| BasicVSR++ | VSR recurrente sin anclas | No disponible en la información | x2/x4 según configuración | No disponible en la información | Público (referencia en la model card) |
| Real-ESRGAN | SR de imagen/vídeo con degradaciones reales | No disponible en la información | x2/x4 | No disponible en la información | Público (referencia en la model card) |
| SwinIR | SR basado en transformer | No disponible en la información | x2/x3/x4 | No disponible en la información | Público (referencia en la model card) |

La comparación cuantitativa con BasicVSR++ se menciona en la model card, pero las cifras no están disponibles en la información proporcionada. MCFT-Net se distingue por requerir anclas HR y por separar el núcleo algorítmico determinista del componente aprendido, lo que facilita la reproducibilidad frente a modelos VSR puramente neuronales.

## Limitaciones y advertencias

- El modelo no es un reemplazo general de VSR sin anclas: requiere un presupuesto de fotogramas HR auténticos y su rendimiento depende de la política de selección de anclas.
- Una red entrenada con base bicúbica no debe usarse con bases modernas (HAT, SwinIR, Real-ESRGAN, EDVR, BasicVSR++) sin reentrenamiento o ajuste fino con la misma familia de base.
- El modo de degradación por defecto es `area` por compatibilidad con checkpoints antiguos; para nuevas ejecuciones en REDS debe pasarse `--degradation bicubic`, de lo contrario la restricción de observación y la característica de confianza no coinciden con la degradación declarada.
- El benchmark se evalúa sobre fotogramas no ancla; los fotogramas ancla se copian directamente del HR real, por lo que incluirlos en métricas agregadas inflaría artificialmente el resultado.
- No se dispone de información sobre sesgos, tasas de alucinación o comportamiento en dominios distintos de REDS y Vimeo-90K; la corrección acotada de la CNN reduce, pero no elimina, el riesgo de artefactos.
- No se especifican limitaciones de idioma (no aplica) ni restricciones comerciales adicionales más allá de la licencia MIT.
- El repositorio tiene 0 descargas y 1 like en el momento de la consulta, lo que sugiere una validación comunitaria muy limitada; conviene verificar los resultados de forma independiente antes de usarlo en producción.
- El tamaño del repositorio (3,1 GB) incluye artefactos y checkpoints; no todo ese peso corresponde a los parámetros del modelo.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/yyektin/MCFT-Net
- Dataset REDS (mirror): https://huggingface.co/datasets/snah/REDS
- Dataset Vimeo-90K mini: https://huggingface.co/datasets/bijijinc/vimeo-90k-mini
- Imagen de visión general del método: https://huggingface.co/yyektin/MCFT-Net/resolve/main/assets/mcft-method-overview.svg
- Logo del proyecto: https://huggingface.co/yyektin/MCFT-Net/resolve/main/assets/mcft-net-logo-dark.png
