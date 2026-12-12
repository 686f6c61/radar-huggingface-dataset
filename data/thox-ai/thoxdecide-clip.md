# Thox-ai/ThoxDecide-Clip

## Resumen

ThoxDecide-Clip es un modelo derivado de LiquidAI/d1-3B (post-entrenado por Liquid AI a partir de LFM2.5-VL-3B) que THOX ha ajustado mediante LoRA de rango 32 sobre la totalidad de los parámetros y fusionado a bf16, con el objetivo de unificar en un único conjunto de pesos dos funciones: conversación ordinaria y decisión estructurada. El modelo responde preguntas tipadas sobre un estado (texto o JSON) en un único paso hacia delante, devolviendo una probabilidad por opción junto con confianza y entropía, sin generar tokens en las rutas de decisión. Esta build, denominada "residency build", está diseñada para ejecutarse de forma residente en el dispositivo ThoxClip, que dispone de 6 GB de memoria de trabajo, detrás del contrato congelado ThoxMind (`POST /v1/thoxmind`, especificación v1.1).

La relevancia de esta ficha es limitada y debe enmarcarse con precisión: se trata de una build documentada como línea base, no promocionada, privada y de uso exclusivamente interno. El autor declara explícitamente que no se ha realizado ninguna publicación pública ni se implica que vaya a hacerse. La model card indica que la build supera a la base sin entrenar en el conjunto reservado (0,797 frente a 0,695) y cumple los umbrales de elección, puntuación dentro de uno, tokens generados, escalado y chat, pero no alcanza los umbrales de noul, puntuación exacta, calibración, brecha de entropía, mínimo suficiente y batería dorada preinscritos para el programa.

El modelo tiene 2.697.198.592 parámetros según los datos de safetensors, aunque la model card declara 3,12B en su tabla de cabecera; esta discrepancia no se resuelve en la información disponible. El repositorio ocupa 5,4 GB e incluye tres ficheros GGUF: la codificación de decisión Q8_0, la codificación de chat Q4_K_M y el proyector de visión en BF16.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (image-text-to-text), derivada de LiquidAI/d1-3B; familia LFM2.5 |
| Parametros totales | 2.697.198.592 según safetensors; la model card declara 3,12B (discrepancia no resuelta) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | 4096 tokens en la configuración de residencia medida |
| Tipos de cuantizacion | Q8_0 (decisión), Q4_K_M (chat), BF16 (proyector de visión) |
| Idiomas soportados | inglés (en) |
| Licencia | lfm-open-license-1.0 (etiquetada como "other" en Hugging Face) |
| Formato de pesos | GGUF (tres ficheros: decisión Q8_0, chat Q4_K_M, mmproj BF16) |

## Arquitectura y entrenamiento

El modelo parte de LiquidAI/d1-3B, un modelo multimodal de la familia LFM2.5 post-entrenado por Liquid AI a partir de LFM2.5-VL-3B, e incorpora una torre de visión congelada que se distribuye como proyector separado (`mmproj-ThoxDecide-3B-BF16.gguf`, 855.762.944 bytes). THOX aplicó un LoRA de rango 32 sobre la forma completa de los parámetros (`d1-3b-lora-r32-v3`, Attempt 3, versión de registro desde la reconciliación CAO del 2026-11-02) y lo fusionó a bf16. Los datos de entrenamiento son de decisión, enrutamiento y chat, autoría de THOX; la model card no detalla el volumen de tokens ni la composición del dataset.

La innovación principal es la separación entre rutas de decisión y rutas de chat sobre los mismos pesos. En las rutas de decisión el modelo no genera tokens: emite directamente una distribución de probabilidad sobre opciones nombradas (sí/no, elección entre opciones, puntuación), acompañada de confianza y entropía. La confianza y la entropía gobiernan la automatización, y las respuestas de baja confianza se escalan al "Mesh" en lugar de adivinar. La build de Clip emplea la codificación Q8_0 de decisión, que es la que se usó en la evaluación del programa, y añade una codificación de chat Q4_K_M generada con `llama-quantize --allow-requantize` a partir de la codificación Chat-Q8_0 de los mismos pesos fusionados, sin reentrenar ni alterar pesos más allá de la cuantización.

## Capacidades

- Decisión estructurada sobre un estado en texto o JSON: respuesta sí/no (noul), elección entre opciones nombradas (choice) y puntuación (score), con una probabilidad por opción, confianza y entropía.
- Cero tokens generados en las rutas de decisión, lo que reduce latencia y coste en automatización.
- Conversación ordinaria con los mismos pesos, servida por la codificación de chat Q4_K_M bajo demanda.
- Entrada de imagen mediante el proyector de visión BF16 (pipeline image-text-to-text), para estados multimodales.
- Escalado automático de decisiones de baja confianza al Mesh.
- Enrutamiento (routing) como caso de uso declarado por las etiquetas del modelo.
- Capacidades multilingües: solo inglés declarado.
- No se documentan tool calling, function calling ni modos de razonamiento extendido en la información disponible.

## Casos de uso

- Enrutamiento de peticiones en el dispositivo: el modelo decide, en un único paso y sin generar tokens, a qué opción nombrada corresponde una petición entrante, devolviendo la probabilidad por opción y la entropía para fijar umbrales de automatización.
- Clasificación binaria con abstención: usando la ruta noul con confianza y entropía, el sistema acepta la respuesta solo por encima de un umbral y escala al Mesh cuando la confianza es baja, evitando decisiones silenciosas erróneas.
- Puntuación y priorización: la ruta score permite valorar elementos de una cola o un estado JSON con una escala fija, útil para triaje interno donde se requiere una nota reproducible.
- Asistente conversacional embebido en ThoxClip: la codificación de chat Q4_K_M (1,67 GB) se carga bajo demanda y permite mantener diálogo en el mismo dispositivo que decide, sin cambiar de modelo.
- Validación de estados multimodales: con el proyector de visión adjunto a la instancia de decisión, el modelo puede responder preguntas tipadas sobre imágenes junto con texto, por ejemplo verificar si una captura cumple una condición.
- Control de calidad interno con registro de confianza: al devolver confianza y entropía por decisión, permite auditar qué fracción de decisiones se tomó con margen suficiente y cuáles se escalaron.

## Benchmarks y rendimiento

La model card únicamente publica el resultado agregado en el conjunto reservado frente a la base sin entrenar, junto con el estado de los umbrales del programa. No se ofrecen cifras de MMLU, HumanEval, GSM8K ni de benchmarks estándar.

| Metrica | Resultado |
|---|---|
| Conjunto reservado, ThoxDecide-3B Attempt 3 | 0,797 |
| Conjunto reservado, base sin entrenar | 0,695 |
| Umbrales superados | choice, score-within-one, tokens-generated, escalation, chat |
| Umbrales no alcanzados | noul, score-exact, calibration, entropy-gap, smallest-sufficient, golden-battery |

No se han publicado resultados de benchmarks estándar en la información disponible.

## Requisitos de hardware

- Memoria residente medida de la instancia de decisión Q8_0 con contexto 4096 y proyector de visión adjunto: 3.722,3 MB de RSS en meseta (llama.cpp `llama-server`, commit `785322d`, host x86_64 de CPU, seis rondas en caliente).
- Instancia de chat Q4_K_M con contexto 4096: 2.877,9 MB de RSS.
- Co-residencia de decisión y chat: 6.600,2 MB, por encima del presupuesto de 6.144 MB de ThoxClip; con chat Q8_0, 6.611,6 MB. Ambas configuraciones quedan rechazadas por presupuesto.
- Margen de la configuración residente por defecto: 2.421,7 MB sobre el presupuesto de 6.144 MB.
- Cada instancia arrastra una asignación anónima fija de aproximadamente 1,28 GB en tiempo de ejecución (una mapeo de ~1,14 GB más heap), invariante al tamaño de contexto, número de slots y ajustes de batch en las pruebas realizadas.
- Despliegue previsto: llama.cpp `llama-server`; el modelo se sirve detrás del contrato ThoxMind (`POST /v1/thoxmind`).
- GPU recomendadas: no disponible; las mediciones publicadas son sobre CPU x86_64.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| ThoxDecide-Clip | 2,70B (safetensors) / 3,12B declarados | 4096 | 0,797 en conjunto reservado propio | lfm-open-license-1.0 | Privado, solo interno |
| LiquidAI/d1-3B (base) | no disponible en la información | no disponible | 0,695 en el mismo conjunto reservado | lfm-open-license-1.0 | Público en Hugging Face |
| LFM2.5-VL-3B (origen de la base) | no disponible en la información | no disponible | no disponible | no disponible | no disponible |

No se dispone de datos de benchmarks estándar para establecer una comparación cuantitativa con alternativas de la misma categoría.

## Limitaciones y advertencias

- Build documentada como línea base, no promocionada, privada y de uso exclusivamente interno; no se ha hecho ni se implica ninguna publicación pública.
- No supera seis de los umbrales preinscritos del programa: noul, score-exact, calibration, entropy-gap, smallest-sufficient y golden-battery.
- Solo admite inglés; no hay soporte multilingüe declarado.
- Contexto limitado a 4096 tokens en la configuración medida.
- Discrepancia entre los parámetros de safetensors (2.697.198.592) y los declarados en la model card (3,12B); conviene verificarla antes de cualquier uso.
- La co-residencia de las instancias de decisión y chat excede el presupuesto de memoria de ThoxClip (6.600,2 MB frente a 6.144 MB), por lo que el chat debe cargarse bajo demanda.
- Las cifras de capacidad del modelo base son de Liquid AI, no afirmaciones de THOX.
- Riesgo de alucinación y sesgos: no documentados en la información disponible.
- Restricciones de licencia: lfm-open-license-1.0; deben revisarse los términos del enlace de licencia de LiquidAI/d1-3B antes de cualquier uso comercial.
- El estado privado del repositorio impide la verificación independiente de los pesos y de la evaluación.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/ThoxDecide-Clip
- Modelo base: https://huggingface.co/LiquidAI/d1-3B
- Licencia del modelo base: https://huggingface.co/LiquidAI/d1-3B/blob/main/LICENSE
