# SuperLogic/Qwen4-35B-A3B-abliterated-Dflash2-GGUF

## Resumen

Qwen4-35B-A3B-abliterated-Dflash2-GGUF es un empaquetado de integración de inferencia, publicado por SuperLogic, sobre el modelo abliterado de SC117 (Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF). No aporta pesos nuevos ni modifica el modelo: reempaqueta el mismo archivo IQ3_XXS en una disposición "trunk-40" que carga de forma nativa el motor Flash2, junto con un cabezal de borrador (draft head) para decodificación especulativa DFlash2.

Se trata de un modelo de arquitectura MoE (mezcla de expertos) de 35.037.607.040 parámetros totales, con aproximadamente 3.000 millones de parámetros activos según la nomenclatura A3B, y una ventana de contexto ampliada a 262K tokens en esta build. El modelo está ablacionado: la alineación de seguridad se ha reducido sustancialmente respecto al Qwen4-35B-A3B original.

Su relevancia radica en la combinación de tamaño MoE, cuantización agresiva IQ3_XXS y aceleración por decodificación especulativa, que permite ejecutar un modelo de 35B en una GPU de portátil con 8 GB de VRAM (RTX 4060 Laptop, sm_89) a velocidades declaradas de ~110 tok/s en chat y ~200 tok/s en edición de código, siempre que se use el motor propietario del autor y no un runtime GGUF genérico.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (mezcla de expertos), variante Qwen4, con layout trunk-40 en esta build |
| Parametros totales | 35.037.607.040 (~35B) |
| Parametros activos | ~3B (denominacion A3B) |
| Longitud de contexto | 262K tokens (habilitada en esta build) |
| Tipos de cuantizacion | IQ3_XXS (pesos, formato GSQ-RCO), IQ4_NL (tabla PLE / n-gram), q4_0 (borrador DFlash2), BF16 (proyector de visión) |
| Idiomas soportados | en, zh |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (archivo trunk-40 nativo del motor Flash2, shards estándar GGUF e indexación de packs) |

## Arquitectura y entrenamiento

El modelo subyacente es un MoE de la familia Qwen4 con 35B parámetros totales y ~3B activos, lo que reduce el coste computacional por token al activar solo una fracción de los expertos en cada paso. La cuantización aplicada (IQ3_XXS con esquema GSQ-RCO) comprime los pesos hasta un tamaño de repositorio de 27,7 GB, incluyendo el proyector de visión BF16, la tabla n-gram en IQ4_NL y el head de borrador DFlash2 en q4_0.

La build no documenta detalles de preentrenamiento (número de tokens, composición del dataset, RLHF/DPO): esa información correspondería al modelo base de Qwen y no se reproduce en la información disponible. La ablación (eliminación de vectores de rechazo) se realizó en el modelo base de SC117 y esta build no la modifica. La innovación técnica destacable es la integración de decodificación especulativa DFlash2 con una ventana de verificación de 16 tokens, búsqueda amplia (`--lookup-max-t 16 --lookup-sizes 4,8,12,16`), coincidencia de sufijos de 24 gramos, caché de expertos por capa (perfil 40x256), K/V en fp16 con 4096 celdas residentes y todos los expertos en RAM (`--ram-experts-gb 12`), lo que permite ejecutar el modelo con una VRAM de ~3 GiB tras el primer arranque.

## Capacidades

- Generación de texto conversacional y de prosa en inglés y chino.
- Razonamiento y modo de pensamiento (etiquetas think) según los tags del repositorio, aunque los números de rendimiento se midieron en modo no-thinking.
- Generación y edición de código, con aceleración específica en ediciones copy-paste (~200 tok/s declarados).
- Visión: el repositorio incluye `mmproj-BF16.gguf`, un proyector de visión heredado del modelo base.
- Soporte de cuantización con imatrix para preservar calidad en IQ3_XXS.
- Compatibilidad con servidor OpenAI-compatible (`/v1`) mediante el motor Flash2.
- Modelo "uncensored": responde a solicitudes que el Qwen4-35B-A3B original rechazaría (ver limitaciones).
- Sin soporte documentado de tool calling ni function calling en la información disponible.

## Casos de uso

- Asistente de chat local en portátil con GPU de 8 GB: el motor Flash2 permite conversaciones multi-turno a ~110 tok/s sobre una ventana de 262K tokens, útil para resúmenes de documentos extensos sin enviar datos a la nube.
- Edición de código asistida de bajo coste: con ~200 tok/s en contextos ya vistos y un head de borrador DFlash2, encaja en flujos tipo copiloto que reescriben fragmentos repetidos de un archivo abierto.
- Revisión y traducción en/fr entre inglés y chino: los dos idiomas declarados cubren tareas de traducción, adaptación de documentación y resúmenes bilingües.
- Investigación sobre inferencia especulativa: el repositorio sirve como banco de pruebas reproducible para evaluar DFlash2, el perfil de enrutamiento de expertos (40x256) y la caché por capa.
- Prototipado de modelos MoE en entornos sin H100: permite validar pipelines MoE de 35B con 32 GB de RAM y una GPU consumer, midiendo cuellos de botella de enrutamiento de expertos.
- Evaluación de modelos ablacionados para estudios de seguridad: útil para comparar tasas de rechazo antes y después de la ablación en tareas controladas, con la advertencia correspondiente.
- Inferencia con visión ligera en local: el proyector BF16 permite tareas de descripción de imagen o extracción de texto si el runtime carga `strata-vision.exe`, aunque no se detalla su calidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks (MMLU, HumanEval, GSM8K, etc.) en la información disponible. Los únicos datos cuantitativos son de rendimiento de inferencia, medidos en una RTX 4060 Laptop de 8 GB (sm_89) con el motor Flash2:

| Metrica | Valor |
|---|---|
| Velocidad media (modo no-thinking, sesion real) | 153,1 tok/s |
| Pico en ventana de 3 s | 217,7 tok/s |
| Tasa de aciertos de cache de expertos | 94,8 % |
| Edicion de codigo sobre contexto ya visto | ~300 tok/s |
| Chat / prosa (tabla del autor) | ~110 tok/s |
| Edicion de codigo (tabla del autor) | ~200 tok/s |
| Contexto habilitado en esta build | 262K |

El propio autor advierte que estos números dependen del motor Flash2 y de una configuración específica; en llama.cpp, Ollama, LM Studio, Unsloth o Strata con los shards estándar se obtiene "velocidad ordinaria", sin cuantificar.

## Requisitos de hardware

- VRAM estimada: ~3 GiB en la caché de expertos tras el primer arranque (el repositorio indica un mínimo de 8 GB de VRAM para la build completa).
- GPU soportadas: NVIDIA con 8 GB de VRAM o más, sm_89 o superior probado (RTX 4060 Laptop 8 GB). No hay datos sobre A100, H100 ni RTX 4090.
- RAM: 32 GB recomendados (los expertos se cargan en RAM con `--ram-experts-gb 12`).
- Sistema operativo: Windows 10/11 o Linux; Python 3.12 o superior.
- Disco: ~30 GB.
- Despliegue con aceleración: exclusivamente el motor Flash2 (binarios `strata.exe`, `strata-vision.exe`, CUDA DLLs); servidor en `http://127.0.0.1:18080` con API OpenAI-compatible en `/v1`.
- Despliegue estándar: los archivos en `standard/` son GGUF normales, compatibles con llama.cpp, Ollama, LM Studio, Unsloth, Strata y cualquier runtime con soporte Qwen4, pero sin las velocidades declaradas.
- Latencia y throughput: ~110 tok/s en chat y ~200 tok/s en edición de código con Flash2; el primer arranque tarda varios minutos en llenar la caché de expertos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| SuperLogic/Qwen4-35B-A3B-abliterated-Dflash2-GGUF | ~35B totales, ~3B activos, IQ3_XXS | 262K | 153 tok/s medio (RTX 4060 Laptop, motor Flash2) | Apache 2.0 | Hugging Face, motor Flash2 en GitHub |
| SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF | ~35B, ~3B activos | No disponible | No disponible | Apache 2.0 (según base) | Hugging Face (modelo base) |
| Qwen4-35B-A3B (original, no ablacionado) | ~35B, ~3B activos | No disponible en la información | No disponible | Apache 2.0 | Disponible por el autor original |

La comparativa se limita al mismo linaje de modelo; no se dispone de datos de benchmarks cruzados con alternativas de igual tamaño o tarea.

## Limitaciones y advertencias

- Modelo ablacionado: el autor advierte explícitamente de que cumple solicitudes dañinas, no éticas, ofensivas o ilegales que el Qwen4-35B-A3B original rechazaría. No debe usarse en producción orientada al público sin filtros externos.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; la cuantización IQ3_XXS degrada calidad frente a pesos de mayor precisión.
- Idiomas: solo inglés y chino, sin soporte declarado de castellano.
- Licencia Apache 2.0: la licencia del modelo base es Apache 2.0, pero el motor Flash2 que aporta las velocidades declaradas tiene su propia distribución (release en Windows) sin licencia detallada en la información disponible.
- Los archivos raíz (trunk40, packs/, dflash2/, expert-profile) no son intercambiables con los shards estándar; mezclarlos impide la carga.
- Speedups dependientes de flags específicos (`--lookup-max-t 16 --lookup-sizes 4,8,12,16`, 24-gram suffix match, 4096 celdas K/V, `--ram-experts-gb 12`) prueba de sm_89; no verificado en otras arquitecturas.
- El autor indica que la build se verificó a nivel de aplicación (tres rutas de API) y no se re-benchmarkeó por cuantización.
- Sin datos de tool calling, function calling ni agentes; no asumir soporte.
- Hardware muy limitante: 8 GB de VRAM mínimo, 32 GB de RAM recomendados y ~30 GB de disco.

## Enlaces

- Hugging Face: https://huggingface.co/SuperLogic/Qwen4-35B-A3B-abliterated-Dflash2-GGUF
- Modelo base: https://huggingface.co/SC117/Qwen4-35B-A3B-abliterated-GSQ-RCO-GGUF
- Motor Flash2: https://github.com/zgsndzq/qwen4-35b-flash2
- Imagen de benchmark: https://raw.githubusercontent.com/zgsndzq/qwen4-35b-flash2/main/docs/copydrafter/nonthink-153toks-peak218.png
