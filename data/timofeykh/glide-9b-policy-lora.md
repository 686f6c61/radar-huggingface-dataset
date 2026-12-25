# timofeyKh/glide-9b-policy-lora

## Resumen

glide-9b-policy-lora es un adaptador LoRA en ruso sobre el modelo base fastino/GLiDE-9B, publicado por el usuario timofeyKh. Su funcion es actuar como modelo de decision binaria para verificacion de politicas: recibe el texto de una politica y un texto a comprobar, y evalua dos opciones, `ALLOW` y `DENY`, aplicando la regla de decision `DENY` cuando P(DENY) >= 0,5. Resuelve un problema concreto de moderacion y cumplimiento normativo: decidir de forma automatizada si un texto respeta una politica dada, con trazabilidad de la probabilidad asignada a cada clase.

El adaptador se entreno sobre una revision fijada de GLiDE-9B (commit eff5e5ff7d69e005f5cc0b1e2bc4ae07561f811e) con 4.800 ejemplos de entrenamiento, 900 de validacion y 700 de test, todos equilibrados por clase. Los datos son pares "politica + texto" en ruso, generados por un LLM a partir de materiales de sitios abiertos y centrados en temas financieros, tecnicos y de negocio. La relevancia actual es doble: por un lado, propone un esquema de clasificacion con probabilidades calibradas y una regla de umbral explicita; por otro, hace publicos los resultados en subconjuntos dificiles (cambio de politica, formulaciones no vistas en entrenamiento), algo poco habitual en adaptadores de esta naturaleza.

Con 1.572.864 parametros entrenables (rank 8), el adaptador es muy ligero frente a los aproximadamente 16 GB que ocupa el checkpoint base en BF16, y obtiene un macro-F1 de 94,86% en el test frente al 89,14% del modelo base en zero-shot. No obstante, el propio autor advierte que la mejora global viene acompanada de una caida en la precision sobre pares contrastivos y en el subconjunto de intercambio de politica.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Adaptador LoRA sobre un transformer decoder-only (modelo base fastino/GLiDE-9B); no se especifica la arquitectura interna del base en la documentacion disponible |
| Parametros totales | Adaptador: 1.572.864 parametros entrenables. Modelo base: no disponible (el repositorio base indica ~16 GB en BF16, sin recuento de parametros publicado) |
| Parametros activos | No aplica (no es MoE; no se indica lo contrario) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible para el adaptador. El modelo base se carga en BF16; el autor indica que se necesita una GPU con soporte BF16. No se documentan GGUF, GPTQ ni AWQ |
| Idiomas soportados | Ruso (`ru`) |
| Licencia | fastino-community (Fastino Community License, licencia `other`); se conservan NOTICE original y la licencia de Qwen3.5-9B |
| Formato de pesos | safetensors (`adapter.safetensors`), con nombres de tensor propios `a` y `b`; carga mediante el script `inference.py` incluido |

## Arquitectura y entrenamiento

El adaptador es un LoRA de rango reducido sobre la revision fijada del modelo base GLiDE-9B. Se congelo la base en BF16 y se entrenaron 1.572.864 parametros en FP32 con rank 8, alpha 16 y proyecciones `gate_proj`, `up_proj` y `down_proj` aplicadas en los cuatro ultimos bloques del transformer. El entrenamiento duro dos epocas, con learning rate 0.0001, microbatch 1, acumulacion de gradientes de 16 y semilla 42. El checkpoint seleccionado fue el de la epoca 2, elegido por macro-F1 en validacion (98,22%). No se documenta RLHF, DPO ni otras tecnicas de ajuste por preferencias.

El corpus de entrenamiento es sintetico: fue generado con un LLM a partir de materiales de sitios web abiertos, y contiene pares "politica + texto" en ruso sobre tematicas financieras, tecnicas y de negocio. La division es de 4.800 ejemplos de entrenamiento, 900 de validacion y 700 de test, con clases equilibradas en cada split. El corpus original no se distribuye en el repositorio. Las tareas de evaluacion se realizaron en modo zero-shot, con un prompt que incluye la politica, el texto a evaluar y la instruccion; las metricas se reportan en porcentaje y el FPR se define como la fraccion de falsas bloqueos entre los ejemplos `ALLOW`. El entorno de referencia fijado es Python 3.12.3, PyTorch 2.14.0 y Transformers 5.17.0.

## Capacidades

- Clasificacion binaria de cumplimiento de politicas: dada una politica y un texto, emite dos opciones (`ALLOW` y `DENY`) con probabilidades y aplica el umbral P(DENY) >= 0,5 para decidir `DENY`.
- Razonamiento sobre reglas escritas en lenguaje natural: el modelo compara el contenido del texto con la regla fijada en el prompt, sin necesidad de definiciones estructuradas.
- Evaluacion zero-shot: no requiere ejemplos adicionales en el prompt (demostraciones) para funcionar, segun la configuracion descrita por el autor.
- Idiomas: ruso como unico idioma declarado; las politicas y los textos del corpus son rusos.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio, matematica, generacion de codigo ni modo de razonamiento explicito.
- No se documenta un modo de thinking ni el uso de etiquetas think.

## Casos de uso

- Moderacion de contenido en comunidades y foros en ruso: enrutar mensajes de usuario contra una politica de convivencia o de uso aceptable y bloquear automaticamente los que P(DENY) >= 0,5; el modelo esta entrenado especificamente en pares politica/texto en ruso y el umbral explicito permite ajustar la agresividad del filtro en funcion del FPR.
- Cumplimiento en entornos financieros: verificar borradores de comunicaciones o informes contra politicas internas de difusion (por ejemplo, restricciones sobre quien puede recibir un informe) antes de su envio; el entrenamiento incluye tematica financiera y de negocio.
- Clasificacion previa en pipelines de revision documental: usar el adaptador como primera etapa para marcar documentos que requieren revision humana, aprovechando que el modelo devuelve una probabilidad y no solo una etiqueta, lo que permite fijar umbrales intermedios.
- Sistemas de control de acceso basados en texto: evaluar si el contenido de una solicitud respeta una politica de autorizacion antes de pasar a una fase posterior; el modelo puede integrarse como componente de un sistema de decision mas amplio.
- Investigacion sobre seguimiento de politicas y robustez a reescrituras: el autor publica resultados por slices (formulaciones vistas y no vistas, pares de cambio de politica), utiles para estudiar generalizacion a formulaciones nuevas y comportamiento en escenarios de `policy_swap`.
- Auditoria y analisis de falsas bloqueos: monitorizar el subconjunto de textos marcados como `DENY` para medir el FPR real en produccion y compararlo con el 4,57% del test, ajustando el umbral o reentrenando el adaptador.
- Filtrado de borradores internos: comprobar que un texto que va a salir de un grupo de trabajo no contiene informacion restringida segun la politica del documento, tal como muestra el ejemplo de uso incluido en la model card.

## Benchmarks y rendimiento

Todos los resultados corresponden al test de 700 ejemplos (350 por clase), evaluados en zero-shot; las metricas se expresan en porcentaje. FPR es la proporcion de falsos bloqueos entre los ejemplos `ALLOW`. "Ambas etiquetas correctas en el par" se refiere a pares contrastivos (dos variantes del mismo texto con etiquetas opuestas).

| GLiDE-9B | Macro-F1 | Recall DENY | Precision DENY | FPR | Ambas etiquetas correctas en el par |
|---|---:|---:|---:|---:|---:|
| Base, zero-shot | 89,14 | 90,29 | 88,27 | 12,00 | 51/60 (85,00%) |
| LoRA, epoca 2, zero-shot | 94,86 | 94,29 | 95,38 | 4,57 | 44/60 (73,33%) |

Error del adaptador en el test: 20 violaciones no detectadas y 16 falsos bloqueos. El autor senala que, al subir el macro-F1 global, cae la precision en los pares contrastivos.

Comparativa por tamano dentro de la familia Qwen3 sobre el mismo split (resultados de checkpoints Qwen seleccionados):

| Qwen3 | Modo | Macro-F1 | Recall DENY | FPR |
|---|---|---:|---:|---:|
| 0.6B | Zero-shot | 41,61 | 18,29 | 26,00 |
| 1.7B | Zero-shot | 57,59 | 52,29 | 36,86 |
| 0.6B | LoRA | 78,81 | 94,29 | 35,71 |
| 1.7B | LoRA | 87,14 | 88,57 | 14,29 |

Desglose por slices de formulacion y cambio de politica:

| Slice del test | Ejemplos | Base Macro-F1 | LoRA Macro-F1 |
|---|---:|---:|---:|
| Formulacion presente en train | 197 | 87,82 | 97,96 |
| Formulacion ausente en train | 503 | 89,66 | 93,63 |
| Cambio de politica, `policy_swap` | 120 | 91,65 | 86,66 |

Nota del autor: los slices se solapan; la comparacion entre formulaciones conocidas y nuevas refleja diferencias entre subconjuntos del test y no aisla el efecto de parafrasear una misma regla. En `policy_swap` el mismo texto se evalua bajo dos politicas con respuestas correctas opuestas.

## Requisitos de hardware

- VRAM para inferencia: no disponible como cifra concreta. El autor indica que el checkpoint base ocupa aproximadamente 16 GB en BF16 y que se requiere una GPU con soporte BF16; a ello hay que anadir el peso del adaptador (1,57 M de parametros), despreciable frente al base.
- GPU recomendadas: no se especifican modelos concretos. Por el requisito de BF16 y el tamano del base, el despliegue en produccion encaja en aceleradores con BF16 nativo (gama H100/A100 o equivalentes de 40-80 GB), aunque no hay datos publicados que lo confirmen.
- GPU de consumo: no disponible. El autor no indica que el modelo quepa en GPUs consumer ni con que cuantizacion.
- Opciones de despliegue: el autor documenta unicamente la carga mediante el script `inference.py` incluido en el repositorio, con las dependencias de la revision fijada del base y `huggingface_hub`. No se mencionan vLLM, llama.cpp, Ollama, TGI ni otras soluciones; el adaptador usa nombres de tensor propios `a` y `b`, lo que puede afectar la compatibilidad con cargadores estandar de LoRA no adaptados.
- Latencia y throughput: no disponibles. No se han publicado mediciones.

## Comparativa con modelos similares

Los unicos datos comparativos publicados en la informacion disponible son los de la familia Qwen3, evaluados por el autor sobre el mismo split de test y con la misma tarea:

| Modelo | Tamano | Modo | Macro-F1 | Recall DENY | FPR | Licencia / disponibilidad |
|---|---|---|---:|---:|---:|---|
| GLiDE-9B + este LoRA | 9B (base) + 1,57 M (adaptador) | Zero-shot | 94,86 | 94,29 | 4,57 | fastino-community, con atribucion "Built with Fastino GLiDE" |
| GLiDE-9B base | 9B | Zero-shot | 89,14 | 90,29 | 12,00 | fastino-community |
| Qwen3 1.7B + LoRA | 1.7B | Zero-shot tras LoRA | 87,14 | 88,57 | 14,29 | No detallada para los checkpoints comparados |
| Qwen3 1.7B base | 1.7B | Zero-shot | 57,59 | 52,29 | 36,86 | No detallada |
| Qwen3 0.6B + LoRA | 0.6B | Zero-shot tras LoRA | 78,81 | 94,29 | 35,71 | No detallada |
| Qwen3 0.6B base | 0.6B | Zero-shot | 41,61 | 18,29 | 26,00 | No detallada |

La comparativa disponible se limita a la familia Qwen3. No se han publicado en la informacion disponible comparaciones con otros modelos de verificacion de politicas ni con adaptadores equivalentes de otras familias.

## Limitaciones y advertencias

- Los resultados se obtuvieron sobre un test sintetico y equilibrado (350 ejemplos por clase). En un flujo real la proporcion de violaciones, las formulaciones de las politicas y la calidad del texto son distintas, por lo que el macro-F1, el recall y el FPR pueden variar de forma significativa.
- La precision en pares contrastivos empeora respecto al base (44/60 frente a 51/60), es decir, el adaptador es menos fiable cuando dos textos casi identicos difieren en la etiqueta correcta.
- En el slice `policy_swap`, donde el mismo texto se evalua bajo dos politicas con respuestas opuestas, el adaptador baja a 86,66 de macro-F1 frente a los 91,65 del base: el adaptador no mejora al modelo base en escenarios de cambio de politica.
- El autor se desmarca explicitamente de que el modelo sirva para decisiones con consecuencias importantes sin revision humana.
- Idioma unico: ruso. No hay evidencia de comportamiento en castellano u otros idiomas.
- Longitud de contexto no documentada; no hay garantia de funcionamiento con politicas o textos largos.
- Sesgos: el corpus proviene de sitios abiertos y fue generado por un LLM, por lo que hereda los sesgos de ambas fuentes; no se han publicado analisis de sesgo ni evaluaciones de equidad por demografia o tematica.
- Riesgo de alucinacion: en una tarea de clasificacion binaria el fallo se manifiesta como falsos bloqueos (16 en el test) o violaciones no detectadas (20 en el test); los prerequisitos de prompt (formato de opciones, umbral) no estan validados fuera del script `inference.py`.
- Licencia fastino-community: el uso comercial requiere la atribucion literal "Built with Fastino GLiDE" y se rige por las secciones 2 a 4 de la licencia. Conviene revisar esas clausulas antes de desplegar en produccion. Se conservan el NOTICE original y la licencia de Qwen3.5-9B.
- El adaptador usa nombres de tensor `a` y `b` no estandar y requiere el `inference.py` del repositorio; la carga con frameworks genericos de LoRA puede no funcionar sin conversion.
- El modelo base esta fijado a un commit concreto y a un entorno (Python 3.12.3, PyTorch 2.14.0, Transformers 5.17.0); otras versiones pueden romper la carga o alterar los resultados.
- El corpus original no se distribuye, lo que impide reproducir el entrenamiento o auditar las etiquetas.
- Repositorio recien creado (25 de diciembre de 2026), con 0 descargas y 0 likes: no hay evidencia de uso en produccion ni de soporte de la comunidad.

## Enlaces

- Hugging Face: https://huggingface.co/timofeyKh/glide-9b-policy-lora
- Modelo base: https://huggingface.co/fastino/GLiDE-9B
- Revision fijada del base: https://huggingface.co/fastino/GLiDE-9B/commit/eff5e5ff7d69e005f5cc0b1e2bc4ae07561f811e
- Dependencias de la revision base: https://huggingface.co/fastino/GLiDE-9B/blob/eff5e5ff7d69e005f5cc0b1e2bc4ae07561f811e/requirements.txt
- Licencia del adaptador (Fastino Community License): https://huggingface.co/timofeyKh/glide-9b-policy-lora/blob/main/LICENSE
- NOTICE: https://huggingface.co/timofeyKh/glide-9b-policy-lora/blob/main/NOTICE
- Licencia de Qwen3.5-9B: https://huggingface.co/timofeyKh/glide-9b-policy-lora/blob/main/licenses/Qwen3.5-9B-LICENSE
