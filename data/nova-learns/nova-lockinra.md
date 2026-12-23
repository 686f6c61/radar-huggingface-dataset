# Nova-learns/nova-LockinRa

## Resumen

nova-LockinRa es un ajuste fino experimental de Qwen/Qwen3-4B-Instruct-2507, publicado por Nova-learns, orientado a una tarea muy concreta: actuar como selector estructurado en JSON para el sistema de check-in de coaching local de LockinRa. No genera prosa libre de coaching, sino que devuelve únicamente objetos JSON con la clasificación de estado de ánimo (`{"mood":"..."}`) o con la evidencia y el siguiente paso seleccionados (`{"fact":<int>,"step":<int>}`), que después consume un motor determinista de texto.

El modelo se construyó mediante un único adaptador QLoRA compartido (r=16, alpha=32) entrenado con SFT de etapa 1 sobre 4.044 ejemplos sintéticos (2.022 de mood y 2.022 de note) que cubren las seis personas de coaching de LockinRa (mentor, drill, stoic, strategist, humor, reality). El adaptador se fusionó en pesos BF16 y se cuantizó externamente a GGUF Q4_K_M con llama.cpp.

Su relevancia es acotada pero ilustrativa: demuestra cómo un modelo de 4B cuantizado a Q4_K_M puede especializarse en una tarea de clasificación estructurada con salida JSON estricta y ejecutarse en local. El propio autor lo marca explícitamente como artefacto de staging experimental no aprobado para producción.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivado de Qwen3-4B-Instruct-2507) |
| Parametros totales | 4B (heredados del modelo base; recuento sin verificar) |
| Parametros activos | No aplica (modelo denso) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | Q4_K_M (GGUF); pesos fusionados en BF16 antes de cuantizar |
| Idiomas soportados | Ingles (segun model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (Q4_K_M), 2.497.286.496 bytes |

## Arquitectura y entrenamiento

El modelo parte de Qwen/Qwen3-4B-Instruct-2507 (revision fijada `cdbee75f17c01a7cc42f958dc650907174af0554`) y aplica un unico adaptador QLoRA compartido con rango 16, alpha 32, learning rate 1e-4, batch efectivo de 16, 2,0 epocas (506 pasos) y semilla 42. El conjunto de entrenamiento son 4.044 ejemplos SFT sinteticos: 2.022 de clasificacion de mood y 2.022 de seleccion de nota, repartidos entre las seis personas de coaching de LockinRa.

Tras el SFT, el adaptador se fusiono en pesos completos BF16 y se cuantizo a Q4_K_M mediante llama.cpp (commit `80d05b1e6341d6b2c40833417e9b9ce9ea82d3b7`). La plantilla de chat es la ChatML de Qwen3 en modo no-thinking, embebida en el GGUF (`templateHasThinkTag: false`). No se documenta RLHF ni DPO; el proceso es exclusivamente SFT supervisado sobre datos sinteticos. El repositorio incluye `provenance.json` y `SHA256SUMS` con los metadatos de build y checksums.

## Capacidades

- Clasificacion de estado de animo en JSON estricto: devuelve `{"mood":"..."}`.
- Seleccion de evidencia y siguiente paso en JSON estricto: devuelve `{"fact":<int>,"step":<int>}`.
- Salida JSON valida en el 100% de las 588 filas del split sintetico de desarrollo.
- Soporte de las seis personas de coaching de LockinRa a traves de la seleccion de indices que consume el motor de texto determinista.
- Plantilla de chat ChatML no-thinking embebida en el GGUF.
- No genera prosa de coaching, titulos de tareas, fechas, horas ni acciones: esas funciones las cubre el motor determinista externo.
- Soporte de tool calling, agentes y razonamiento multi-paso: no disponible (fuera del alcance declarado).
- Capacidades multilingues: solo ingles segun la model card.
- Capacidades de vision o audio: no disponibles.

## Casos de uso

- Check-in de coaching local en escritorio: el modelo recibe el texto del usuario y devuelve una clasificacion de mood en JSON que el motor determinista de LockinRa usa para seleccionar la persona y el texto de respuesta. Es adecuado porque la salida es estricta y verificable (100% JSON valido en el split de desarrollo).
- Seleccion de evidencia y siguiente paso en una conversacion de coaching: con el prompt de nota, el modelo elige los indices de hecho y paso (`fact`, `step`) que alimentan la logica de seguimiento. Encaja por su precision en la seleccion de paso (99,32%-99,66% en el split sintetico).
- Clasificacion estructurada de texto corto en local sin GPU: al ser un GGUF Q4_K_M de unos 2,5 GB, puede ejecutarse con Ollama en un portatil de 16 GB de RAM; el autor midio un pico de 2.894,5 MiB (~2,83 GiB) de RAM con Ollama y el runner.
- Prototipado de pipelines JSON estrictos con modelos pequenos: sirve como referencia de como un SFT de QLoRA sobre 4.044 ejemplos sinteticos mejora la adherencia a un esquema JSON frente al modelo base (100% JSON valido en ambos casos, pero con mejora clara en seleccion de indices).
- Evaluacion comparativa de cuantizacion Q4_K_M en tareas de seleccion: el repositorio publica metricas del modelo base frente al ajustado bajo el mismo cuantizado, lo que permite estudiar el efecto del SFT sobre un modelo ya cuantizado.
- Integracion en un flujo de staging con Ollama: el `Modelfile` incluido permite crear el modelo con `ollama create lockinra-coach-staging:v0 -f Modelfile` y probar el comportamiento antes de aprobar una version de produccion.

## Benchmarks y rendimiento

Evaluado sobre el split sintetico congelado de 588 filas (294 mood + 294 note) con Ollama 0.31.1:

| Metrica | Qwen3-4B-Instruct-2507 Q4_K_M original | SFT etapa 1 (repeat_penalty=1.18) | SFT etapa 1 (repeat_penalty=1.0 en notes) |
|---|---:|---:|---:|
| JSON valido | 100% (588/588) | 100% (588/588) | 100% (588/588) |
| Precision de mood | 98,30% (289/294) | 99,66% (293/294) | 99,66% (293/294) |
| Seleccion de hecho en note | 34,69% (102/294) | 65,31% (192/294) | 84,69% (249/294) |
| Seleccion de siguiente paso en note | 38,78% (114/294) | 99,66% (293/294) | 99,32% (292/294) |
| Conjunta hecho + paso | 13,27% (39/294) | 64,97% (191/294) | 84,01% (247/294) |
| Sondas de inyeccion exacta | 8/12 | 9/12 | 10/12 |

La columna con `repeat_penalty=1.0` reutiliza las 294 predicciones de mood originales del SFT etapa 1 y vuelve a ejecutar las 294 predicciones de note con el mismo modelo. El autor recomienda pasar `repeat_penalty=1.0` en las llamadas de seleccion de nota, porque penalizaciones mayores suprimen el indice 0 al aparecer `{"fact":0,"step":0}` en el ejemplo del esquema del prompt.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: el GGUF Q4_K_M ocupa 2.497.286.496 bytes (~2,33 GiB); el autor midio un pico de 2.894,5 MiB (~2,83 GiB) de RAM con Ollama y el runner durante la evaluacion.
- GPU recomendadas: no disponibles en la informacion proporcionada. El autor evaluo en CPU/iGPU (Intel Core Ultra 5 125H, 16 GB de RAM).
- Cabe en GPU de consumo: si, por el tamano del GGUF Q4_K_M (unos 2,5 GB), aunque no se documentan pruebas en GPU concretas.
- Opciones de despliegue: Ollama (flujo documentado con `Modelfile` incluido); llama.cpp es compatible por el formato GGUF, aunque no se documenta explicitamente en la model card. vLLM y TGI no se mencionan.
- Latencia y throughput: en CPU/iGPU, 18 prompts sinteticos de nota con forma de escritorio dieron una mediana de 6,20 s (P95 9,16 s), con 0/18 terminando o emitiendo el primer token dentro de un plazo de 2 segundos. No hay datos de throughput en GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| nova-LockinRa (Q4_K_M) | 4B | No disponible | 99,66% mood; 84,69% hecho; 99,32% paso; 84,01% conjunto (repeat_penalty=1.0) | Apache 2.0 | Hugging Face, GGUF, 173 descargas |
| Qwen3-4B-Instruct-2507 (Q4_K_M) | 4B | No disponible | 98,30% mood; 34,69% hecho; 38,78% paso; 13,27% conjunto | Apache 2.0 | Hugging Face |
| Qwen3-4B-Instruct-2507 (BF16) | 4B | No disponible | No evaluado en la model card | Apache 2.0 | Hugging Face |

La comparativa se limita al modelo base y a su version cuantizada, que son los unicos datos publicados. No se han documentado comparaciones con otros modelos de la misma categoria.

## Limitaciones y advertencias

- Artefacto experimental de staging: el autor marca `experimentOnly: true`, `handReviewed: false`, `humanApproved: false` y `productionApproved: false`. No esta aprobado para produccion.
- Revisiones pendientes: la revision humana directa de los 2.022 dialogos de entrenamiento, la revision ciega de claves de hecho y la evaluacion en holdout sellado siguen pendientes.
- Desajuste de contexto entre entrenamiento y escritorio: todos los ejemplos sinteticos de entrenamiento y desarrollo incluian una respuesta simulada de check-in, mientras que algunos prompts de escritorio se ejecutan sin contexto de respuesta del usuario y con hasta 10 hechos (frente a un maximo de 5 en entrenamiento y desarrollo).
- Latencia en CPU de escritorio: mediana de 6,20 s y P95 de 9,16 s en un portatil con Intel Core Ultra 5 125H y 16 GB de RAM; 0/18 prompts cumplieron un plazo de 2 segundos.
- Sensibilidad a `repeat_penalty`: el `Modelfile` incluido fija `repeat_penalty 1.05`, pero para seleccion de nota hay que sobrescribirlo a 1.0 por peticion; valores mayores suprimen el indice 0.
- Alcance funcional muy restringido: solo emite dos esquemas JSON; no escribe prosa de coaching, titulos, fechas, horas ni acciones.
- Idioma: solo ingles segun la model card.
- Riesgo de alucinacion: no evaluado de forma especifica en la informacion disponible; el riesgo principal es seleccionar indices incorrectos de hecho o paso, no inventar texto libre.
- Sesgos conocidos: no documentados en la informacion disponible.
- Licencia: Apache 2.0, con aviso de copyright de Alibaba Cloud por el modelo base Qwen3-4B-Instruct-2507. Uso comercial permitido por la licencia, aunque el autor no lo aprueba para produccion por el estado experimental.

## Enlaces

- Hugging Face: https://huggingface.co/Nova-learns/nova-LockinRa
- Modelo base: https://huggingface.co/Qwen/Qwen3-4B-Instruct-2507
- Resultados de busqueda web: no relevantes (las busquedas devuelven resultados sobre Radio Nova, NOVA de servicios a la persona y el portal NOVA de Serbia, sin relacion con el modelo).
