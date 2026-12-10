# tjarvis91/qovaryx-3b-scratch-base

## Resumen

Qovaryx 3B scratch base es un artefacto de investigación publicado por el desarrollador independiente tjarvis91 (J.E. Herizon LLC, que opera como JE Horizon). No es un modelo entrenado: se trata de un sustrato de pesos inicializados aleatoriamente con semilla 17, pensado como base para experimentos de preentrenamiento. La model card es explícita al respecto: "Random-initialized weights. Training is required before this artifact can perform a useful language or classification task". Por tanto, no genera texto coherente, no razona y no resuelve tareas hasta que alguien lo entrene.

La arquitectura declarada es `FinanceDecoder`, un transformer decoder con anchura 2944, 32 capas, 16 cabezas de atención, anchura feed-forward de 7680 y vocabulario de 32 000 tokens. La longitud máxima de secuencia configurada es de 4096 tokens. El nombre "3B" es una etiqueta de familia, no un resultado de benchmark ni una medición de parámetros verificada.

Su relevancia actual es limitada y muy específica: sirve como plantilla de configuración y tokenizador para quienes quieran reproducir o auditar la familia Qovaryx, y como ejemplo de publicación transparente de un checkpoint no entrenado. No debe confundirse con el producto comercial Qovaryx 3.1.22.0 de Microsoft Store, que es un rebalanceador determinista de carteras de ETF sin IA, ni con los especialistas Q-* entrenados, que son checkpoints separados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `FinanceDecoder` (transformer decoder) |
| Parametros totales | no disponible (la etiqueta "3B" es de familia, no una medicion) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (maximo configurado) |
| Tipos de cuantizacion | no disponible (solo se publican pesos PyTorch sin cuantizar) |
| Idiomas soportados | en (declarado; sin entrenamiento no hay capacidad linguistica real) |
| Licencia | Apache-2.0 |
| Formato de pesos | `pytorch_model.pt` (PyTorch), mas `config.json` y `tokenizer.json` |

Otros datos de configuracion: anchura 2944, 32 capas decoder, 16 cabezas de atencion, anchura feed-forward 7680, vocabulario 32 000. Tamano del repositorio: 6,1 GB.

## Arquitectura y entrenamiento

La arquitectura es un transformer decoder denso denominado `FinanceDecoder`, con las dimensiones indicadas en la tabla anterior. No hay innovaciones técnicas documentadas más allá de la configuración estándar de atención multi-cabeza y feed-forward. La model card menciona "mecanismos de arquitectura opcionales" que requerirían código, configuración y entrenamiento compatibles, pero no especifica cuáles ni aporta evidencia de su funcionamiento.

El punto crítico es que no ha habido entrenamiento. Los pesos están inicializados aleatoriamente con semilla 17, sin datos de preentrenamiento, sin RLHF, sin DPO y sin ajuste supervisado. La model card elimina explícitamente afirmaciones históricas sobre "cognición de nivel frontera" o calidad de backends opcionales. La carga del modelo requiere las clases `FinanceDecoder` y `DecoderConfig` del paquete `bleeding_edge.model.decoder`, que no se incluyen en el repositorio; el binario compilado Q-Office-Suite tampoco proporciona ese código Python fuente.

## Capacidades

- Generación de texto: no disponible en el estado actual; los pesos aleatorios no producen texto coherente.
- Razonamiento, código y matemáticas: no disponible sin entrenamiento.
- Tool calling / function calling: no implementado ni documentado.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponible; solo se declara inglés como idioma, sin capacidad efectiva.
- Capacidades especiales (modo thinking, visión, audio): no disponibles.
- Uso como sustrato de investigación: es su única función real, como base para experimentos de preentrenamiento y como plantilla de configuración y tokenizador.

## Casos de uso

- Reproducción de experimentos de preentrenamiento: el checkpoint sirve como punto de partida con una configuración fija (2944 de anchura, 32 capas, vocabulario de 32 000) para estudiar curvas de aprendizaje desde inicialización aleatoria con semilla controlada.
- Auditoría de arquitectura: investigadores pueden inspeccionar `config.json` y `tokenizer.json` para verificar las dimensiones declaradas de la familia Qovaryx sin depender de los especialistas entrenados.
- Pruebas de pipelines de entrenamiento: al ser un checkpoint sin entrenar, permite validar infraestructura de carga, distribución y checkpoints sin riesgo de sobreajuste previo.
- Docencia sobre publicación de modelos: ejemplifica una model card que declara honestamente la ausencia de entrenamiento y retira afirmaciones no respaldadas, útil como caso de estudio de transparencia.
- Desarrollo de tokenizadores compatibles: el `tokenizer.json` de 32 000 tokens puede reutilizarse en variantes de la familia con el mismo vocabulario.
- Comparación de inicializaciones: permite estudiar el efecto de la semilla 17 frente a otras inicializaciones en la misma arquitectura, midiendo propiedades estadísticas de los pesos antes de entrenar.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El `model-index` de la model card contiene una entrada con la lista de resultados vacía (`"results": []`), y el autor declara explícitamente `n = 0` evaluaciones de tarea sobre estos pesos sin entrenar.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible con precisión, ya que no se han publicado los parámetros totales verificados. El repositorio ocupa 6,1 GB en `pytorch_model.pt`, lo que sugiere un orden de magnitud de miles de millones de parámetros en fp32; en fp16 cabría previsiblemente en GPUs de 16-24 GB, pero es una estimación, no un dato publicado.
- GPU recomendadas: no disponible; el autor ha retirado las afirmaciones históricas sobre "ajuste general de hardware".
- ¿Cabe en GPU de consumo? No confirmado. Por tamaño de archivo es plausible en tarjetas de 24 GB (RTX 3090, RTX 4090) en precisión reducida, pero requiere verificación.
- Opciones de despliegue: no hay soporte estándar. La carga requiere las clases `FinanceDecoder` y `DecoderConfig` de `bleeding_edge.model.decoder`, no incluidas. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI, y el pipeline está marcado como `inference: false`.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No disponible. No se han identificado en la información proporcionada modelos comparables de la misma familia o categoría (checkpoints base sin entrenar de código abierto con arquitectura propietaria). Cualquier comparación con modelos entrenados de ~3B parámetros (por ejemplo, familias densas de uso común) sería engañosa, ya que este artefacto no ejecuta tareas.

## Limitaciones y advertencias

- Pesos aleatorios sin entrenar: el modelo no produce lenguaje útil ni clasificaciones válidas. Cualquier uso en producción es inviable sin un ciclo de entrenamiento previo.
- Sin evaluación: `n = 0` evaluaciones de tarea; no existe intervalo de confianza ni métrica aplicable.
- Dependencia de código no incluido: la carga requiere `bleeding_edge.model.decoder`, ausente del repositorio y no suministrado por el binario Q-Office-Suite.
- Confusión de identidad: no debe confundirse con Qovaryx 3.1.22.0 (rebalanceador de ETF determinista de Microsoft Store) ni con los especialistas Q-* entrenados, que son checkpoints separados con sus propias dependencias y límites.
- Riesgo de atribución indebida: la model card advierte que los resultados de experimentos entrenados por separado no pueden atribuirse a este checkpoint sin entrenar, ni que un especialista se haya entrenado necesariamente a partir de estos pesos exactos.
- Advertencia financiera: clasificación no equivale a señal de trading; los clasificadores entrenados sobre esta arquitectura no constituyen una señal de inversión sin cumplir el umbral de preparación de trading predeclarado por el autor.
- Licencia: Apache-2.0 permite uso comercial del artefacto, pero el autor recomienda revisar por separado el código y los datos de terceros que se usen para entrenarlo.
- Idiomas: solo se declara inglés; no hay capacidad multilingüe demostrada.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tjarvis91/qovaryx-3b-scratch-base
- Registro canónico de superficies y autoridad: https://jehorizon.com/status/
- Producto Qovaryx ETF rebalancer: https://jehorizon.com/qovaryx/
- Metodología del rebalanceador: https://jehorizon.com/qovaryx/methodology/
- Umbral de preparación de trading: https://jehorizon.com/research/trading-readiness-bar/
- Notas de investigación públicas: https://github.com/thron-j/qovaryx-ai-research
- Información de la empresa: https://jehorizon.com/llms.txt
- Discord de la comunidad: https://discord.gg/PtuHZDv5ju
- Soporte: support@jehorizon.com
