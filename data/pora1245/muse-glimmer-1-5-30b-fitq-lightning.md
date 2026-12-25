# pora1245/Muse-Glimmer-1.5-30B-FITQ-Lightning

## Resumen

Muse-Glimmer-1.5-30B-FITQ-Lightning es un paquete de checkpoints cuantizados en precisión mixta (formato propio FITQ 1.0) del modelo multimodal Muse-Glimmer-1.5-30B de meta-models, publicado por el usuario pora1245. Incluye tres niveles de cuantización (`t4-max`, `t3-max` y `t2-max`), borradores de decodificación especulativa "Golden DFlash-2" de 3 y 5 capas, y un codificador de visión compartido con streaming de RAM (`vision_t4.fitq`), todo empaquetado en un único repositorio de 32,5 GB.

El objetivo es ejecutar un modelo de 30B parámetros con entrada de imagen y texto sobre GPU de consumo de 8, 12 y 16 GB en Windows 11 nativo y Linux, mediante el motor HDLab Lightning v5.2, con decodificación especulativa por árbol y cuantización trellis. La relevancia práctica es que permite inferencia multimodal de un modelo grande en VRAM limitada: el peso activo declarado es de 9,30 GiB para `t3-max` y 12,65 GiB para `t4-max`, y el encoder de visión en modo streaming no ocupa VRAM permanente según la model card.

La ficha se limita a los datos publicados en la información disponible: no hay resultados de benchmarks de evaluación de tareas (MMLU, HumanEval, GSM8K) ni datos de entrenamiento del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base multimodal de 30B; cuantización FITQ con pesos trellis) |
| Parametros totales | 30B (nombre del modelo base Muse-Glimmer-1.5-30B) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | No especificada de forma nominal; contexto efectivo declarado por perfil: 82K (t4-max + 5L), 150K (t4-max + 3L), 585K (t3-max + 5L en 16 GB+), 40K (t3-max + 3L en 12 GB Windows estricto), hasta 252K sin drafter en Linux |
| Tipos de cuantizacion | FITQ 1.0 en precisión mixta con trellis; variantes `t4-max` (12,65 GiB activos), `t3-max` (9,30 GiB activos), `t2-max` |
| Idiomas soportados | en, ko, multilingüe |
| Licencia | apache-2.0 |
| Formato de pesos | FITQ (`model.fitq`), `vision_t4.fitq`, borradores DFlash-2 |

## Arquitectura y entrenamiento

No se dispone de información sobre la arquitectura interna del modelo base (tipo de transformer, número de capas o composición del dataset de entrenamiento). La model card del paquete cuantizado sí describe los componentes de la cuantización y la inferencia: checkpoints FITQ 1.0 de precisión mixta con compresión trellis, borradores de decodificación especulativa DFlash-2 "Golden" de 3 y 5 capas que se emparejan con el modelo principal mediante verificación por árbol (Tree Verify v5.1), con parámetros `draft_k` y `draft_tree` específicos por borrador (`k=11`, árbol `7,2,1,1` para el 3L; `k=15`, árbol `11,2,1,1` para el 5L), y un codificador de visión multimodal compartido (`vision_t4.fitq`) que se carga en streaming desde RAM.

El motor HDLab Lightning v5.2 aporta una rejilla RHT 2D amplia para `sm_120` y una optimización de atención denotada "unsplit Glimmer O". Las métricas de fidelidad del autor son distribucionales, no de tareas: `t3-max` reduce la KL forward sobre `STD24` a 0,0674 (-17,5% frente a `t3` uniforme de 0,0817), con p95 KL de 0,2141 y Top-1 del 93,10%, llevando los cambios de alta confianza (p >= 0,90) de 0,417% a 0,136% (-67,3%). `t4-max` obtiene KL forward de 0,0250 (-19,9% frente a `t4` uniforme de 0,0312), p95 KL de 0,0486, Top-1 del 96,22% y Top-5 del 99,72%, con cambios de alta confianza de 0,040% (5 de 12.463). El autor afirma cero cambios en las categorías `agentic`, `code`, `stem` y `structured`. No se indican datos de RLHF ni DPO.

## Capacidades

- Generación de texto y razonamiento en inglés, coreano y multilingüe.
- Entrada de imagen y texto (`image-text-to-text`) mediante el encoder de visión compartido `vision_t4.fitq`, que puede descargarse aparte si no se necesita visión.
- Decodificación especulativa con borradores DFlash-2 de 3 y 5 capas y verificación por árbol para acelerar la generación.
- Perfiles de contexto flexible por configuración: de 15K-22K (8 GB estricto con drafter) hasta 585K (16 GB+ con `t3-max` y drafter 5L).
- Soporte de categorías de uso citadas por el autor: `agentic`, `code`, `stem`, `structured` (sin detalles adicionales en la información disponible).
- Capacidad multimodal completa, con opción de desactivar la entrada de imagen.
- No se describe modo de razonamiento explícito ni etiquetas think en la información disponible.
- No se especifica soporte de tool calling ni función definida.

## Casos de uso

- Asistente multimodal local en estación de trabajo con RTX 5080 (16 GB): usar `t4-max` con borrador 5L para máxima exactitud (194 tok/s a T=0, 167 a T=0,6) y ventana efectiva de 82K, suficiente para análisis de documentos con imágenes.
- Procesamiento de capturas y documentos con OCR contextual en PC de consumo: la visión en modo streaming no ocupa VRAM permanente (923 MB de disco), lo que permite análisis de facturas, tickets o informes con un modelo de 30B en 12 GB.
- Atención al cliente en coreano e inglés: el idioma `ko` es prioritario (el perfil "Maximum Accuracy & Korean Quality" está recomendado para coreano), con contexto de 82K-150K para conversaciones multi-turno largas.
- Generación de código y razonamiento STEM en Linux con 12 GB: `t3-max` + drafter 3L ofrece 168/165 tok/s en RTX 5080 y 70/65 tok/s en RTX 3060, con 131K-186K de contexto efectivo.
- Experimentación con agentes y flujos multi-paso: el borrador permite latencias bajas (hasta 224 tok/s en `t3-max` + 5L) y el autor reporta cero cambios de alta confianza en `agentic`.
- Servidor de contexto largo con 12 GB en Linux: usar `t3-max` sin drafter para 215K-252K de contexto efectivo y priorizar así tareas de resumen de documentos extensos.
- Prototipado en 12 GB con Windows 11 estricto: `t3-max` + 3L con perfil `k=11` y 40K de contexto seguro, adecuado para chat y análisis de texto de longitud media.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible (no hay MMLU, HumanEval, GSM8K ni similares). Las únicas métricas del autor son de fidelidad de la cuantización frente al modelo original y de velocidad:

| Metrica | t3-max | t4-max |
|---|---|---|
| STD24 Forward KL | 0,0674 (-17,5% vs t3 0,0817) | 0,0250 (-19,9% vs t4 0,0312) |
| p95 KL | 0,2141 (-18,5%) | 0,0486 (-25,0%) |
| Top-1 | 93,10% | 96,22% |
| Top-5 | no disponible | 99,72% |
| Cambios alta confianza (p>=0,90) | 0,136% (-67,3%) | 0,040% (-54,5%) |
| Peso activo | 9,30 GiB | 12,65 GiB |

| Perfil | Velocidad T=0 / T=0,6 (RTX 5080) | Velocidad T=0 / T=0,6 (RTX 3060) | Contexto efectivo |
|---|---|---|---|
| t3-max + 5L | 224 / 216 tok/s | 90 / 93 tok/s | 585K (16GB) |
| t4-max + 5L | 194 / 167 tok/s | no disponible | 82K |
| t4-max + 3L | 136 / 131 tok/s | no disponible | 150K |
| t3-max + 3L | 168 / 165 tok/s | 70 / 65 tok/s | 40K Win / 131K-186K Linux |
| t3-max sin drafter | 72 / 71 tok/s | 29 / 29 tok/s | 104K Win / 252K Linux |
| t2-max + 3L (8 GB, próximamente) | 232 / 223 tok/s | 98 / 97 tok/s | 15K-22K (sin drafter 79K-88K) |
| t2-max + 5L (8 GB, próximamente) | 245+ / 241+ tok/s | 115 / 111 tok/s | 46K-95K (3L: 112K-161K) |

## Requisitos de hardware

- VRAM activa: 9,30 GiB con `t3-max` y 12,65 GiB con `t4-max`; `t2-max` orientado a 8 GB (marcado "coming soon" en la model card, pendiente de publicación de `model.fitq`).
- GPU recomendadas por el autor: RTX 5080 (16 GB) como referencia; RTX 3060 (12 GB) soportada para el perfil de 12 GB; RTX 3060 también referenciada para 8 GB.
- Compatibilidad con GPU de consumo: sí, en 8, 12 y 16 GB según combinación de checkpoint y borrador; en Windows 11 estricto el contexto y el rendimiento quedan más restringidos que en Linux o con Windows en modo limpio sin iGPU de pantalla.
- Despliegue: motor HDLab Lightning v5.2 en Windows 11 nativo y Linux; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Descarga selectiva obligatoria: no clonar el repo completo (32,5 GB); descargar solo tier de VRAM, borrador y `vision_t4/` (perfil 16 GB permite descargar ~14,5 GB para `t3-max` + 5L + visión, o ~18,1 GB para `t4-max` + 5L + visión).
- Encoder de visión: `vision_t4.fitq` ocupa 923 MB de disco y 0 MiB de VRAM permanente en modo streaming; puede omitirse si no se requiere imagen.
- Hardware referenciado en la model card: `sm_120` (RTX 5080), RTX 3060; no se mencionan A100, H100 ni otras GPUs de centro de datos.

## Comparativa con modelos similares

No se dispone en la información proporcionada de datos de modelos cuantizados equivalentes de otros autores (tamaño, contexto, rendimiento, licencia y disponibilidad) para una comparación fiable. Comparación interna del propio paquete:

| Variante | Peso activo | Licencia | Estado |
|---|---|---|---|
| t3-max + 5L | 9,30 GiB | apache-2.0 | disponible |
| t4-max + 5L | 12,65 GiB | apache-2.0 | disponible |
| t2-max | no disponible | apache-2.0 | "coming soon" (pendiente de publicar) |

## Limitaciones y advertencias

- El modelo base no aporta información sobre datos de entrenamiento, sesgos conocidos ni tasa de alucinación; el autor menciona una versión `t2-max v3` de "Korean anti-hallucination 95/100", lo que sugiere problemas de alucinación en coreano en versiones anteriores.
- No se publican benchmarks de tareas (conocimiento, código, matemáticas), solo métricas de fidelidad de cuantización; la calidad final de cualquier caso de uso no puede validarse con los datos disponibles.
- El tamaño real del repo (32,5 GB) excede la VRAM de cualquier GPU de consumo; la descarga selectiva es obligatoria y el no hacerlo impide el despliegue en 8/12/16 GB.
- `t2-max/model.fitq` puede no estar presente en el momento de la consulta (los perfiles de 8 GB se marcan como "coming soon"); los usuarios de 8 GB pueden no tener el paquete completo todavía.
- El contexto efectivo declarado varía enormemente según combinación y sistema operativo (from 15K a 585K); no debe asumirse una ventana fija sin comprobar el perfil concreto.
- Rendimiento dependiente de Windows 11 estricto (iGPU de pantalla) frente a Linux, con caídas de contexto efectivo de 40K frente a 131K-186K en el mismo par de modelos.
- Depende de un motor propio no estándar (HDLab Lightning v5.2); no hay soporte declarado para vLLM, llama.cpp, Ollama o TGI, lo que limita la integración en stacks existentes.
- Los idiomas principales son inglés y coreano; el rendimiento en español o contextos multilingües no está verificado.
- La licencia declarada es Apache-2.0, pero el repo incluye `USAGE_POLICY.md` que debería revisarse antes de uso comercial; la model card indica incluirlo en la descarga.

## Enlaces

- Hugging Face: https://huggingface.co/pora1245/Muse-Glimmer-1.5-30B-FITQ-Lightning
- Modelo base: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B
- Modelo base asistente: https://huggingface.co/meta-models/Muse-Glimmer-1.5-30B-assistant (referenciado en metadatos)
- Motor HDLab Lightning: https://github.com/pora1245/hdlab-Lightning
- Enlaces solo presentes en los metadatos: no disponibles; no hay paper, blog ni demo adicionales en la información proporcionada.
