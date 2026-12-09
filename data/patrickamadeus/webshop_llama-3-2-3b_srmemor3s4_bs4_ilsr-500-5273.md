# patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.500.5273

## Resumen

webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.500.5273 es un checkpoint de ajuste fino (fine-tuning) del modelo meta-llama/Llama-3.2-3B-Instruct, publicado por el usuario patrickamadeus en Hugging Face. Se trata de los pesos correspondientes al paso 500 de un entrenamiento planificado a 5.273 pasos, dentro de un experimento de investigación denominado "imagined-experience" (repositorio github.com/patrickamadeus/imagined-experience, rama repro/srreal, brazo SRmemoR3S4, ejecución srrwsmemor3s4). No es un modelo de propósito general ni un lanzamiento de producto: es un artefacto intermedio de un estudio de aprendizaje por refuerzo o memoria sobre la tarea WebShop.

El modelo hereda la arquitectura y el tamaño del Llama-3.2-3B-Instruct original: un transformer denso de 3.212.749.824 parámetros (aproximadamente 3,2 mil millones). El nombre del checkpoint sugiere un entrenamiento con batch size 4 (bs4) y algún esquema de memoria o recompensa (SRmemoR3S4), orientado presumiblemente a la tarea de compra web WebShop, aunque la model card no detalla la metodología ni los datos.

Su relevancia es limitada para uso práctico: cuenta con 0 descargas y 0 likes, no declara pipeline, idiomas ni resultados de evaluación, y representa un estado parcial de entrenamiento (paso 500 de 5.273), por lo que no debe considerarse un modelo final convergido. Resulta útil únicamente como referencia de reproducibilidad para quien siga el proyecto de investigación citado.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (derivado de Llama-3.2-3B-Instruct) |
| Parametros totales | 3.212.749.824 |
| Parametros activos | no aplica (modelo denso, no MoE) |
| Longitud de contexto | no disponible (heredada del modelo base, no declarada en la model card) |
| Tipos de cuantizacion | no disponible (solo se publican pesos safetensors sin cuantizar) |
| Idiomas soportados | no disponibles |
| Licencia | llama3.2 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

La arquitectura subyacente es la del Llama-3.2-3B-Instruct de Meta: un transformer decoder-only denso con atención por grupos (GQA) y tokenizador BPE, del que este checkpoint conserva todos los hiperparámetros estructurales. El ajuste fino se realizó sobre el modelo instruct ya alineado, partiendo de sus pesos como inicialización.

El entrenamiento corresponde a un schedule de 5.273 pasos, del cual se publican únicamente los pesos del paso 500. El identificador del experimento (SRmemoR3S4, batch size 4) apunta a un esquema de memoria o recompensa aplicado sobre la tarea WebShop, pero la model card no especifica el número de tokens de entrenamiento, la composición del dataset, ni si se emplearon técnicas como RLHF, DPO o aprendizaje por refuerzo con recompensa basada en entorno. El estado del optimizador no se incluye en el repositorio; solo se conservan los pesos. La carpeta `resume/` contiene la configuración exacta de entrenamiento, los hashes del dataset y el commit de git, lo que permite la reproducibilidad del experimento pero no aporta información pública adicional en la model card.

## Capacidades

- Generación de texto y razonamiento conversacional, heredados del modelo base Llama-3.2-3B-Instruct.
- Capacidad de seguir instrucciones y mantener diálogos multi-turno, sujeta a la degradación propia de un checkpoint intermedio (paso 500 de 5.273).
- Posible especialización hacia la tarea WebShop (navegación y compra en entornos web simulados), según el nombre del experimento, aunque no está documentada en la model card.
- Soporte de tool calling y function calling: no confirmado para este checkpoint; el modelo base lo soporta parcialmente, pero el ajuste fino puede haber alterado esta capacidad.
- Capacidades multilingües: no declaradas; se asume el perfil del modelo base, no verificado.
- Modo thinking, visión o audio: no disponibles.

## Casos de uso

- Reproducción de experimentos de investigación: sirve para replicar el estado del entrenamiento en el paso 500 del proyecto imagined-experience y comparar curvas de aprendizaje.
- Estudio de degradación por checkpoint intermedio: permite analizar cómo evoluciona la calidad del modelo antes de completar el schedule de 5.273 pasos.
- Investigación en agentes para entornos web: si el ajuste está orientado a WebShop, puede emplearse como punto de partida para estudiar políticas de navegación y compra en entornos simulados.
- Comparación de esquemas de memoria o recompensa: el identificador SRmemoR3S4 sugiere variantes experimentales que pueden contrastarse con otros brazos del mismo proyecto.
- Docencia y divulgación: útil para ilustrar cómo se publican checkpoints parciales y cómo se estructura un repositorio de investigación reproducible (carpeta resume/ con hashes y commit).
- Base para fine-tuning posterior: al conservar la arquitectura Llama-3.2-3B, puede reutilizarse como inicialización en experimentos que no requieran un modelo convergido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia en fp16: aproximadamente 6,4 GB solo para pesos, más overhead de activaciones y caché KV; en la práctica, entre 8 y 10 GB.
- VRAM estimada en cuantización de 8 bits: alrededor de 3,5-4 GB; en 4 bits (GGUF Q4): alrededor de 2-2,5 GB.
- GPU recomendadas: A100, H100 o L40S para entrenamiento o inferencia en fp16 a gran escala; RTX 4090, RTX 3090 o RTX 4080 para inferencia en fp16 o cuantizada.
- Cabe en GPU de consumo: sí, en tarjetas con 8 GB o más en fp16 y en tarjetas con 4-6 GB en cuantización de 4 bits (RTX 3060, RTX 4060, etc.).
- Opciones de despliegue: vLLM, TGI, llama.cpp, Ollama y transformers con accelerate, siempre que se conviertan los pesos safetensors al formato requerido.
- Latencia y throughput estimados: no disponibles; al ser un modelo de 3B, se espera un throughput alto en GPU modernas, pero no hay mediciones publicadas para este checkpoint.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|
| webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.500.5273 | 3,21 B | no disponible | llama3.2 | Hugging Face, 0 descargas | Checkpoint intermedio de investigación |
| meta-llama/Llama-3.2-3B-Instruct | 3,21 B | 128 K (según model card oficial) | llama3.2 | Hugging Face, ampliamente usado | Modelo base alineado, convergido |
| Qwen2.5-3B-Instruct | 3,09 B | 32 K (ampliable) | Apache 2.0 | Hugging Face | Alternativa de tamaño similar con licencia permisiva |
| Phi-3.5-mini-instruct | 3,8 B | 128 K | MIT | Hugging Face | Alternativa de tamaño similar, licencia permisiva |

La comparación se limita a parámetros, contexto y licencia; no hay datos de rendimiento de este checkpoint que permitan comparar calidad.

## Limitaciones y advertencias

- Checkpoint intermedio: corresponde al paso 500 de 5.273, por lo que no está convergido y su calidad puede ser inferior a la del modelo base.
- Sin evaluación publicada: no hay benchmarks, métricas ni validación de capacidades; no debe usarse en producción sin evaluación propia.
- Sesgos: hereda los sesgos del Llama-3.2-3B-Instruct y los del dataset de ajuste, no documentados.
- Riesgo de alucinación: presente como en cualquier modelo de lenguaje; el ajuste parcial puede incrementarlo al no haber completado el entrenamiento.
- Idiomas: no declarados; el soporte multilingüe no está verificado.
- Licencia llama3.2: impone restricciones de uso comercial y obligaciones de atribución; debe revisarse antes de cualquier despliegue.
- Repositorio de 12,9 GB: incluye pesos y posiblemente artefactos de entrenamiento; verificar el contenido antes de descargar.
- Sin estado del optimizador: no es posible reanudar el entrenamiento exactamente desde este checkpoint sin la configuración de `resume/`.
- Sin pipeline declarado: no se garantiza compatibilidad directa con las herramientas de inferencia estándar sin conversión previa.

## Enlaces

- Hugging Face: https://huggingface.co/patrickamadeus/webshop_Llama-3.2-3B_SRmemoR3S4_bs4_ILSR.500.5273
- Modelo base: https://huggingface.co/meta-llama/Llama-3.2-3B-Instruct
- Repositorio del proyecto: https://github.com/patrickamadeus/imagined-experience
