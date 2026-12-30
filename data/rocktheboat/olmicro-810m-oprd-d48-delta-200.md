# RockTheBoat/olmicro-810m-OPRD-D48-delta-200

## Resumen

Olmicro 810M · D48 delta · step 200 es un punto de control experimental de destilación de conocimiento publicado por el usuario RockTheBoat en Hugging Face. Se construye sobre el modelo base `allenai/olmicro-810m-base` (810.354.816 parámetros de pesos completos, según los metadatos del Hub) y aplica una variante de destilación denominada OPRD con un delta D48 en el paso 200 del entrenamiento. No es un modelo listo para producción: es un artefacto intermedio de investigación publicado para trazabilidad.

El problema que aborda es la destilación entre dos puntos de control del estudiante: el objetivo declarado es transferir el comportamiento de `stage1-step0191000` hacia `stage1-step0181000`, con batch 64 y un pico de learning rate de 5e-06. El resultado publicado no mejora al estudiante original: la NLL final en Dolma held-out es de 2,21629 frente a 2,20696 del estudiante original (menor es mejor), una degradación de aproximadamente 0,0093 nats.

Su relevancia es puramente metodológica: documenta un resultado negativo reproducible de una técnica de destilación sobre un modelo pequeño, con código de entrenamiento enlazado. Dado que el repositorio tiene 0 descargas y 0 likes en el momento de la consulta y no se acompaña de model card con especificaciones de despliegue, debe tratarse como material de laboratorio, no como modelo desplegable.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo base `allenai/olmicro-810m-base`; requiere `custom_code`, por lo que la arquitectura exacta no está documentada en la información disponible) |
| Parametros totales | 810.354.816 (metadatos del Hub) |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | no disponible |
| Licencia | no disponible |
| Formato de pesos | safetensors (tamaño del repo: 1,6 GB) |

## Arquitectura y entrenamiento

La información disponible no describe la arquitectura interna del modelo base más allá de su nombre (`olmicro-810m-base`, familia Olmicro de AI2) y la etiqueta `custom_code`, que indica que la carga requiere `trust_remote_code` y, por tanto, ejecución de código Python propio del repositorio. No se documentan el número de capas, las dimensiones ocultas, el tipo de atención ni si emplea mecanismos híbridos o SSM.

El entrenamiento documentado corresponde a una destilación experimental con la técnica OPRD, etiquetada como D48 delta, en el paso 200. Los hiperparámetros declarados son batch 64 y pico de learning rate 5e-06. La distinción se establece entre dos checkpoints: `stage1-step0191000` como fuente y `stage1-step0181000` como destino. La métrica reportada es la NLL en Dolma held-out: 2,21629 para este modelo frente a 2,20696 para el estudiante original. No se mencionan datos de RLHF, DPO, SFT posterior ni composición del dataset de entrenamiento. El código de entrenamiento está enlazado en el repositorio de GitHub del autor (`adamo1139/OPRD-Link`, rama/commit `ada3116`, ruta `olmicro`).

## Capacidades

- No se documentan capacidades específicas en la model card proporcionada.
- Por herencia del modelo base (`allenai/olmicro-810m-base`, familia Olmicro de AI2), cabría esperar generación de texto y modelado de lenguaje autoregresivo, pero no está confirmado en la información disponible.
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingües: no disponibles.
- Capacidades especiales (modo de razonamiento, visión, audio): no disponibles.
- El repositorio incluye código personalizado (`custom_code`), lo que sugiere definiciones de arquitectura no estándar en el transformador, pero no se detalla su funcionalidad.

## Casos de uso

- **Reproducción de experimentos de destilación**: el modelo y su código de entrenamiento permiten reproducir la configuración OPRD-D48-delta con batch 64 y LR 5e-06 y verificar la NLL en Dolma held-out. Adecuado porque el artefacto incluye la métrica exacta de referencia y el repositorio de entrenamiento.
- **Estudio de resultados negativos en destilación**: sirve para analizar por qué una técnica de destilación degrada la NLL del estudiante (2,21629 frente a 2,20696). Apropiado como ablación documentada en un artículo técnico.
- **Evaluación de checkpoints intermedios**: con 810M parámetros y 1,6 GB en safetensors, cabe en una GPU de consumo y permite analizar el efecto del paso 200 en la evolución del entrenamiento.
- **Investigación de robustez de `custom_code`**: el modelo es un caso de estudio sobre por qué las etiquetas `custom_code` deben revisarse antes de habilitar `trust_remote_code` en entornos no confiables.
- **Generación de texto en prototipos**: si se confirma que hereda las capacidades del base, podría usarse para experimentos de generación de bajo presupuesto en GPU únicas, aunque no hay evidencia publicada de calidad de generación.
- **Benchmarking de infraestructura de inferencia**: al ser un checkpoint de 810M en safetensors, es útil para probar rutas de carga con código personalizado en frameworks que lo soporten.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. El único dato de rendimiento es una métrica de validación de entrenamiento:

| Métrica | Valor | Notas |
|---|---|---|
| Dolma held-out NLL | 2,21629 | Checkpoint step 200 con OPRD-D48-delta |
| Dolma held-out NLL (estudiante original) | 2,20696 | Referencia publicada por el autor |

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible en la información proporcionada. Como referencia basada únicamente en el tamaño de pesos: 810M parámetros en FP16 requieren aproximadamente 1,6 GB de pesos, más memoria de activaciones y KV-cache no determinada.
- GPU recomendadas: no disponible; con 1,6 GB de pesos en FP16 es probable que quepa en GPUs de consumo de 8-12 GB, pero esto no está confirmado por el autor.
- Opciones de despliegue: no documentadas. El modelo requiere `trust_remote_code`, por lo que la compatibilidad con vLLM, llama.cpp, Ollama o TGI no está garantizada ni verificada.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Licencia | Notas |
|---|---|---|---|---|
| Olmicro 810M D48 delta step 200 (este) | 810.354.816 | no disponible | no disponible | Checkpoint experimental OPRD; NLL Dolma held-out 2,21629 |
| allenai/olmicro-810m-base | no disponible | no disponible | no disponible | Modelo base declarado; estudiante original con NLL 2,20696 |
| Otros modelos de 800M-1B | no disponible | no disponible | no disponible | No se han identificado comparables específicos en la información proporcionada |

## Limitaciones y advertencias

- Sesgos conocidos: no disponible. No hay análisis de sesgos publicado.
- Riesgo de alucinación: esperable en un modelo de 810M entrenado en inglés y sin datos de alineación; no hay evaluación específica disponible.
- Limitaciones de contexto o idioma: no disponible; no se declara la longitud de contexto ni los idiomas soportados.
- Restricciones de licencia: la licencia no está disponible en la información proporcionada, por lo que no se puede asumir uso comercial sin consultar la licencia del modelo base `allenai/olmicro-810m-base`.
- Requiere revisión manual del código personalizado antes de habilitar `trust_remote_code`; la model card lo advierte de forma explícita.
- Métrica inferior al estudiante original: la NLL en Dolma held-out (2,21629) es peor que la del estudiante (2,20696), por lo que no hay evidencia de mejora por la destilación aplicada.
- Repositorio sin señal de adopción (0 descargas, 0 likes en el momento de la consulta) y creado y actualizado el 2026-12-30; probablemente no contenga un tokenizer ni pipeline funcional completo.
- No hay información de cuantizaciones disponibles ni de soporte en motores de inferencia estándar.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/RockTheBoat/olmicro-810m-OPRD-D48-delta-200
- Modelo base: https://huggingface.co/allenai/olmicro-810m-base
- Código de entrenamiento: https://github.com/adamo1139/OPRD-Link/tree/ada3116/olmicro
