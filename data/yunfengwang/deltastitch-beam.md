# yunfengwang/DeltaStitch-Beam

## Resumen

DeltaStitch Beam es un checkpoint de proyección experimental publicado por Yunfeng Wang (release 0.2.0) que deriva sus capacidades lingüísticas directamente de los parámetros preentrenados de Qwen4, sin entrenamiento adicional ni destilación clásica. Se apoya en un modelo base GGUF de Qwen4-35B-A3B de Unsloth (cuantización UD-IQ2_XS) y aplica una proyección propia, denominada DeltaStitch, que reconstruye una red MoE de 30 etapas DeltaNet y 10 etapas de atención grouped-query con 4.294 de los 10.240 expertos enrutados originales, activando ocho expertos por etapa.

El modelo resuelve un problema de investigación concreto: comprimir y reordenar un MoE grande manteniendo parcialmente su comportamiento, mediante un motor CPU personalizado de 40 etapas y kernels para Apple Silicon. No es un modelo listo para producción: el propio autor lo etiqueta como research y advierte de que es poco fiable para decisiones factuales o chat general. Su interés actual reside en el estudio de compresión de expertos, análisis de fallos y reproducibilidad de pipelines de proyección sobre modelos abiertos.

El tamaño expandido es de 16.294.982.960 bytes para 16.243.965.260 entradas numéricas (incluyendo índices y escalas), superior al shard GGUF de origen (12.954.108.000 bytes). El contexto máximo, el número exacto de parámetros totales y activos y los tipos de cuantización del checkpoint final no están detallados en la información disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE híbrido: 30 etapas DeltaNet + 10 etapas de atención grouped-query, motor CPU personalizado de 40 etapas |
| Parametros totales | No disponible (16.243.965.260 entradas numéricas expandidas, incluyendo índices y escalas) |
| Parametros activos | No disponible (activa 8 expertos por etapa sobre 4.294 expertos enrutados retenidos) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Origen UD-IQ2_XS (GGUF); checkpoint expandido con filas cuantizadas int8 y escalas en coma flotante |
| Idiomas soportados | Chino (zh) |
| Licencia | Apache 2.0 |
| Formato de pesos | Checkpoint propio DeltaStitch (`beam.npz` + `abc.zlib` + `config.json`, expandido a `beam.ds`); no cargable con AutoModel; requiere un shard GGUF de Qwen4-35B-A3B para la expansión |

## Arquitectura y entrenamiento

DeltaStitch Beam no entrena un modelo nuevo: construye una red de 40 etapas a partir de los parámetros preentrenados de Qwen4-35B-A3B. Retiene 4.294 de los 10.240 expertos enrutados y activa ocho por etapa. La red combina 30 etapas DeltaNet (atención lineal) con 10 etapas de atención grouped-query. La proyección cambia coordenadas en grupos de cuatro y almacena filas cuantizadas con escalas en coma flotante. El receptor verifica almacenamiento inicializado a cero y puntuaciones en blanco antes de rellenar los arrays; no intervienen backbone preentrenado pequeño, estudiante previo, diálogos de entrenamiento, actualizaciones de gradiente ni optimizador.

La construcción se realiza con el paquete DeltaStitch 0.2.0 (PyPI) sobre Python 3.12 en macOS arm64, usando `libggml-base.dylib` de llama.cpp b13368 y el shard `UD-IQ2_XS` de `unsloth/Qwen4-35B-A3B-GGUF` fijado por hash. Se midió un umbral de enrutamiento acumulado del 96,5 % sobre sondas sintéticas. El texto normal carece de las filas auxiliares PLE; las respuestas estructurales de rol están fusionadas en el checkpoint. No se reporta número de tokens de entrenamiento porque no hay entrenamiento con gradientes. El presupuesto por defecto de respuesta es de 36 tokens.

## Capacidades

- Generación de texto en chino con respuestas cortas (presupuesto por defecto de 36 tokens).
- Resolución de preguntas de desarrollo de un solo token en un conjunto de evaluación propio (66/112 exactas en la variante Beam).
- Conversación multi-turno básica mediante el comando `chat` del paquete DeltaStitch, con `/reset` para limpiar historial.
- Retención parcial de contexto: recuerda un nombre cambiado en conversaciones de tres turnos.
- Capacidad de razonamiento limitada: falla al recalcular una hora actualizada y pierde el seguimiento de posesiones.
- No dispone de tool calling, function calling, capacidades de agente, visión, audio ni modo de razonamiento extendido documentados.
- Multilingüismo restringido al chino (zh) según la model card.

## Casos de uso

- Investigación en compresión de MoE: usar el checkpoint para estudiar cómo la retención selectiva de expertos (4.294 de 10.240) y el reordenamiento por proyección afectan al comportamiento lingüístico, comparando variantes Split, Arc y Beam.
- Análisis de fallos de repetición: reproducir las trazas de diagnóstico incluidas en `evidence/` para caracterizar bucles de repetición y pérdida de contexto en modelos proyectados.
- Auditoría de reproducibilidad: ejecutar `python3 evidence/audit.py` y verificar el SHA-256 de cabeceras y payloads (`533df2f4…`) para validar pipelines de expansión deterministas.
- Evaluación de kernels para Apple Silicon: emplear el kernel incluido en `src/deltastitch/` como banco de pruebas de inferencia CPU en macOS arm64 con `VECLIB_MAXIMUM_THREADS=6`.
- Docencia y divulgación sobre arquitecturas híbridas: ilustrar la combinación de DeltaNet y grouped-query attention en una red de 40 etapas con presupuesto de respuesta acotado.
- Estudio de cuantización int8 con escalas flotantes: analizar el compromiso entre tamaño expandido (16,3 GB) y precisión en tareas de un solo token.
- No se recomienda su uso en atención al cliente, generación de código en producción, decisiones factuales ni chat general, según las propias advertencias del autor.

## Benchmarks y rendimiento

Resultados publicados en la model card sobre preguntas de desarrollo en chino (una respuesta de un token; exacto exige el token seguido inmediatamente de stop; crédito de par solo si ambas variantes pasan):

| Variante | Primer token / 112 | Exacto / 112 | Ambos / 56 | Exacto sin token objetivo / 32 |
|---|---:|---:|---:|---:|
| Split | 8 | 0 | 0 | 0 |
| Arc | 74 | 59 | 25 | 22 |
| Beam | 81 | 66 | 29 | 22 |

En cuatro conversaciones de tres turnos, ocho de doce respuestas se detuvieron dentro de los 36 tokens. Beam recordó un nombre cambiado, falló al calcular una hora actualizada, inventó detalles, repitió texto y perdió el seguimiento de posesiones. No se han publicado resultados de MMLU, HumanEval, GSM8K ni otros benchmarks estándar en la información disponible. El autor indica que no hay una aceleración medida frente a Qwen4 completo.

## Requisitos de hardware

- Almacenamiento: al menos 30 GB libres para el shard GGUF de origen y el checkpoint expandido; el modelo expandido ocupa 16.294.982.960 bytes.
- RAM: "ample RAM" según el autor; no se especifica cifra mínima. Con 16,3 GB de checkpoint expandido, se recomienda al menos 32 GB de memoria unificada en Apple Silicon.
- GPU: no se documentan GPU NVIDIA; el runtime está pensado para Apple Silicon (macOS arm64) con Xcode Command Line Tools y `libggml-base.dylib` de llama.cpp b13368.
- Consumer GPU: compatibilidad con GPU consumer no disponible; el paquete incluye un kernel específico para Apple Silicon.
- Despliegue: paquete DeltaStitch 0.2.0 desde PyPI o desde el repositorio; comandos `deltastitch inspect`, `deltastitch build` y `deltastitch chat`. No es compatible con AutoModel, vLLM, TGI ni Ollama según la información disponible.
- Latencia y throughput: no disponibles; el autor no reporta speedup frente a Qwen4 completo.
- Entorno de referencia: Python 3.12.14, numpy 2.5.5, regex 2026.12.10, gguf-py 0.19.0; reproducción exacta en otros entornos numéricos no verificada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeltaStitch Beam | 16,24 M de entradas numéricas expandidas; 4.294 expertos retenidos | No disponible | 66/112 exactas en evaluación propia | Apache 2.0 | HF + PyPI (research) |
| Qwen4-35B-A3B (base, Unsloth GGUF) | 35B totales, 3B activos (según nomenclatura) | No disponible en la información | Referencia completa; sin speedup medido frente a Beam | No disponible en la información | GGUF en Hugging Face |
| Variante Arc de DeltaStitch | Misma construcción, otra disposición | No disponible | 59/112 exactas | Apache 2.0 | Incluida en el repositorio |
| Variante Split de DeltaStitch | Misma construcción, otra disposición | No disponible | 0/112 exactas | Apache 2.0 | Incluida en el repositorio |

No se dispone de comparativas con otros modelos de la misma categoría (proyecciones de MoE o checkpoints de investigación similares) en la información proporcionada.

## Limitaciones y advertencias

- Fiabilidad muy baja: el autor la declara no fiable para decisiones factuales o chat general; solo apta para investigación en compresión y análisis de fallos.
- Alucinación documentada: inventa detalles, repite texto y pierde el seguimiento de posesiones en conversaciones de tres turnos.
- Contexto e idioma: solo chino (zh); longitud de contexto no disponible; presupuesto de respuesta por defecto de 36 tokens.
- Sesgo de evaluación: los prompts de desarrollo se reutilizaron al seleccionar configuraciones y la evaluación ya había informado el desarrollo en el momento del lanzamiento; el subconjunto "token ausente" puede incluir caracteres objetivo dentro de tokens de entrada más largos.
- Dependencia del modelo base: requiere un shard GGUF con hash fijado de `unsloth/Qwen4-35B-A3B-GGUF` para la expansión; no es un modelo autocontenido hasta ejecutar `deltastitch build`.
- Incompatibilidad de carga: no se puede cargar con AutoModel; requiere el intérprete y el runtime propios.
- Licencia Apache 2.0: permite uso comercial según la licencia, pero el estado experimental y las advertencias del autor desaconsejan su uso en producción.
- Reproducibilidad: la reproducción exacta en entornos numéricos distintos al de referencia (Python 3.12.14, gguf-py 0.19.0) no está verificada.
- Tamaño expandido superior al shard de origen: 16,3 GB frente a 12,95 GB; el ahorro de descarga no implica ahorro de memoria en ejecución.

## Enlaces

- Hugging Face: https://huggingface.co/yunfengwang/DeltaStitch-Beam
- Informe técnico (PDF): https://huggingface.co/yunfengwang/DeltaStitch-Beam/resolve/main/DeltaStitch-Beam.pdf
- Blog: https://deltastitch-emvyvc6wqp1.qoder.zone/blog.html
- Explorador de los 56 pares: https://deltastitch-emvyvc6wqp1.qoder.zone/
- Registros crudos (evidence): https://huggingface.co/yunfengwang/DeltaStitch-Beam/tree/main/evidence
- Perfil del autor en GitHub: https://github.com/vra/
- Paquete DeltaStitch 0.2.0 en PyPI: https://pypi.org/project/deltastitch/0.2.0/
- Wheel directo: https://deltastitch-emvyvc6wqp1.qoder.zone/deltastitch-0.2.0-py3-none-any.whl#sha256=eaf4df8dbf317ba89318de2ce774ed8bc9516de16e79c7b5eea1e6b2fcc5febe
- Modelo base GGUF: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF
- Shard fijado: https://huggingface.co/unsloth/Qwen4-35B-A3B-GGUF/resolve/3260a77d6f04ad2a5b227b1915b6a1d148140fad/UD-IQ2_XS/Qwen4-35B-A3B-UD-IQ2_XS-00001-of-00002.gguf
- llama.cpp b13368: https://github.com/ggml-org/llama.cpp/releases/tag/b13368
