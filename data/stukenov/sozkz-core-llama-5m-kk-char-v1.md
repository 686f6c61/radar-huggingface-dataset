# stukenov/sozkz-core-llama-5m-kk-char-v1

## Resumen

`sozkz-core-llama-5m-kk-char-v1` es un modelo de generacion de texto de arquitectura Llama, desarrollado por el usuario `stukenov`, especializado en kazajo (`kk`) y con un enfoque poco habitual: tokenizacion a nivel de caracter. Con 4.952.320 parametros (aproximadamente 5 millones), se trata de un modelo extremadamente pequeno, orientado a experimentacion e investigacion mas que a produccion generalista.

El modelo se distribuye bajo licencia MIT en formato safetensors, es compatible con la libreria `transformers` y con `text-generation-inference`, y esta entrenado sobre el dataset `TilQazyna/Til-Corpus`. Su relevancia radica en explorar el paradigma character-level para una lengua de recursos limitados como el kazajo, donde los tokenizadores subword entrenados en corpus multilingues suelen fragmentar en exceso el vocabulario nativo.

El acceso al repositorio es restringido (gated): es necesario aceptar las condiciones en Hugging Face antes de descargar los pesos. A fecha de la informacion disponible no registra descargas ni likes.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Llama (transformer decoder-only) |
| Parametros totales | 4.952.320 (aprox. 5M) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | kazajo (`kk`) |
| Licencia | MIT |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El modelo emplea la arquitectura Llama, un transformer decoder-only con atencion causal, en una configuracion de escala muy reducida (5 millones de parametros). La caracteristica diferencial es el procesamiento a nivel de caracter (`char` en el identificador), lo que implica que la unidad de tokenizacion es el caracter individual en lugar de subpalabras o bytes. Este diseno simplifica el vocabulario y evita problemas de cobertura en kazajo, pero incrementa la longitud efectiva de las secuencias para un mismo texto.

El entrenamiento se realizo sobre el corpus `TilQazyna/Til-Corpus`, segun los metadatos del repositorio. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset, la longitud de contexto usada durante el preentrenamiento ni sobre si hubo fases de ajuste fino supervisado, RLHF o DPO. El tag `pretrained` sugiere que se trata de un modelo base sin alineamiento posterior. Tampoco se documentan innovaciones tecnicas adicionales como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto en kazajo a nivel de caracter.
- Modelo base de preentrenamiento, sin ajuste instructivo documentado.
- Soporte de la pipeline `text-generation` de `transformers`.
- Compatibilidad con `text-generation-inference` y endpoints compatibles.
- No se documenta soporte de tool calling ni function calling.
- No se documenta soporte de agentes ni razonamiento multi-paso.
- No se documenta capacidad multilingue fuera del kazajo.
- No se documenta vision, audio ni modo de razonamiento explicito.

## Casos de uso

- Investigacion en tokenizacion character-level: el modelo sirve como banco de pruebas para estudiar como afecta la tokenizacion por caracter a la perplejidad y a la calidad de generacion en lenguas de recursos limitados como el kazajo.
- Experimentos academicos de escalado: con 5M de parametros, permite reproducir curvas de escalado y comparar arquitecturas Llama en un regimen de computo muy bajo, util en docencia y prototipado rapido.
- Generacion de texto sintetico para aumento de datos: puede emplearse para producir borradores de texto en kazajo que luego se filtran y revisan manualmente, ampliando corpus pequenos.
- Pruebas de pipelines de despliegue: su tamano minimo permite validar integraciones con `text-generation-inference`, endpoints compatibles y flujos de CI sin coste significativo de GPU.
- Analisis de morfologia y ortografia kazaja: al operar por caracter, facilita tareas de modelado de secuencias cortas y estudio de patrones ortograficos del kazajo.
- Educacion en NLP: ejemplo didactico de modelo Llama completo y entrenable en hardware consumer para explicar tokenizacion, atencion y generacion autoregresiva.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: inferior a 1 GB en precision completa (fp32, ~20 MB de pesos) y aun menor en fp16/bf16; el cuello de botella sera el contexto y el overhead del runtime, no los pesos.
- GPU recomendadas: cualquier GPU consumer moderna (RTX 3060, RTX 4090) es sobrada; tambien ejecuta en CPU sin problema.
- Cabe en GPU consumer: si, en practicamente cualquier GPU con al menos 1-2 GB de VRAM, e incluso en CPU.
- Opciones de despliegue: `transformers`, `text-generation-inference` (segun tags), y previsiblemente `llama.cpp` u `Ollama` si se convierte a GGUF, aunque no se documenta soporte oficial.
- Latencia y throughput estimados: no disponibles; por el tamano, la latencia sera muy baja en GPU y aceptable en CPU, pero no hay mediciones publicadas.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sozkz-core-llama-5m-kk-char-v1 | 4,95M | no disponible | kazajo | MIT | Gated en HF |
| Modelos Llama pequenos de referencia (p. ej. Llama 3.2 1B) | ~1.000M | 128K | multilingue | Llama Community License | Abierto en HF |
| Modelos character-level de investigacion (p. ej. ByT5-small) | ~300M | 512-1024 | multilingue | Apache 2.0 | Abierto en HF |

No se dispone de modelos comparables directamente en la misma categoria (Llama character-level para kazajo de ~5M de parametros) en la informacion proporcionada; la comparativa anterior es orientativa por escala y enfoque.

## Limitaciones y advertencias

- Modelo base sin ajuste instructivo: no sigue instrucciones de forma fiable y puede producir texto incoherente o repetitivo.
- Tamano muy reducido (5M de parametros): capacidad limitada de coherencia a largo plazo, conocimiento factual minimo y alta probabilidad de alucinacion.
- Tokenizacion por caracter: secuencias mas largas para el mismo texto, lo que reduce el contexto efectivo en tokens y aumenta el coste computacional por palabra.
- Cobertura linguistica restringida al kazajo; no se garantiza un comportamiento correcto en otros idiomas.
- Acceso restringido (gated): es necesario aceptar condiciones en Hugging Face antes de usar los pesos, lo que puede complicar la automatizacion en pipelines.
- Licencia MIT: permite uso comercial, pero al ser un modelo base sin alineamiento, el usuario asume la responsabilidad sobre sesgos y contenidos generados.
- No hay documentacion sobre sesgos, datos de entrenamiento ni evaluaciones de seguridad; no se recomienda su uso en produccion orientada a usuarios finales sin ajuste y validacion previas.
- No se documenta la longitud de contexto soportada, lo que impide planificar tareas de contexto largo.

## Enlaces

- Hugging Face: https://huggingface.co/stukenov/sozkz-core-llama-5m-kk-char-v1
- Dataset de entrenamiento: https://huggingface.co/datasets/TilQazyna/Til-Corpus
- No se han encontrado papers, blogs, repositorios adicionales ni demos en la informacion disponible.
