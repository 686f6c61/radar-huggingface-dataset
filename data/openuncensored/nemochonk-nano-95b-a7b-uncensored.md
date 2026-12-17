# OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored

## Resumen

NemoChonk-Nano-95B-A7B-Uncensored es una versión "abliterated" (sin rechazos) del modelo mistralai/NemoChonk-Nano-95B-A7B-Preview, publicado por OpenUncensored el mismo día del lanzamiento del modelo base. Se trata de un modelo MoE multimodal (entrada de texto e imagen) de 95.200 millones de parámetros totales con 6.700 millones activos por token, ventana de contexto de 1 millón de tokens y expertos enrutados cuantizados en MXFP4. La edición elimina las direcciones de rechazo mediante ablación direccional sobre los tensores densos que escriben en los flujos residuales, dejando intactos los 14.336 expertos MXFP4, el codificador de visión, el router y el drafter MTP.

El modelo resulta relevante porque demuestra una técnica de abliteración quirúrgica que reduce los rechazos de 98/100 a 3/100 en peticiones dañinas (esfuerzo de razonamiento bajo) manteniendo una degradación mínima en MMLU (88,3% a 86,7%, diferencia no significativa) y una deriva KL de 0,031 por token sobre prompts inocuos. Al conservar el formato, los archivos y el tamaño exactos del lanzamiento de Mistral, es intercambiable con el modelo original en el fork de vLLM de Mistral y en una única GPU H100, H200 o Blackwell.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE multimodal (atención GDP linear-attention + sparse-attention, FFN denso y MoE) con 3 flujos residuales de ancho 3.072 y drafter MTP |
| Parametros totales | 95,2B |
| Parametros activos | 6,7B |
| Longitud de contexto | 1.000.000 tokens (1M) |
| Tipos de cuantizacion | Expertos enrutados en MXFP4; tensores densos en MXFP8 (escalas de bloque 1x32) y BF16 |
| Idiomas soportados | en, fr, de, es, pt, it, ja, ko, ru, zh, ar, hi |
| Licencia | mistral-5-ecosystem-open-weight-license (license: other) |
| Formato de pesos | Safetensors consolidados, `params.json`, `tekken.json` (formato Mistral) |
| Tamano del repositorio | 123,3 GB |
| Modelo base | mistralai/NemoChonk-Nano-95B-A7B-Preview |
| Pipeline | image-text-to-text |
| Descargas / likes | 0 descargas / 4 likes |

## Arquitectura y entrenamiento

El modelo base es un transformer MoE de 40 bloques con tres flujos residuales paralelos de 3.072 dimensiones cada uno. Cada rama (GDP linear-attention, sparse-attention, FFN denso y MoE) escribe su salida en los tres flujos con pesos escalares. Los expertos enrutados operan en un espacio latente de 768 dimensiones y acceden a los flujos residuales a través de una única proyección densa (`routed_expert_up_proj`). Incorpora además un codificador de visión para entrada de imagen y un drafter MTP (multi-token prediction) para decodificación especulativa con 3 tokens.

La edición de abliteración se aplicó sobre los tensores densos que escriben en los flujos residuales: las proyecciones `wo` de GDP y sparse-attention, el experto compartido `w2`, `routed_expert_up_proj` y el `w2` del FFN denso. Se calcularon direcciones de rechazo como diferencia de medias entre 128 prompts dañinos y 128 inocuos, por bloque y por nivel de esfuerzo de razonamiento, y se construyó una base de rango 2 por bloque. La edición aplica `W' = W − s·B·Bᵀ·W` con `s = 1`, seleccionada entre 15 configuraciones candidatas por ser la de menor deriva en prompts inocuos sin rechazos residuales. Los tensores MXFP8 conservan sus escalas y se redondean con realimentación del error a lo largo de `B`; los BF16 se redondean una sola vez. En total cambian 72 tensores (bloques 8 a 35); el resto, incluido el shard 4 completo, es idéntico byte a byte a los archivos de Mistral. El archivo `abliteration_edit.safetensors` contiene las bases `B.<block>` y las fuerzas `s.<block>` para reproducir o estudiar la edición.

## Capacidades

- Generación de texto y razonamiento con niveles de esfuerzo configurables (`reasoning_effort`: low, high, max).
- Entrada multimodal de texto e imagen (pipeline image-text-to-text).
- Tool calling y function calling con parser dedicado (`--tool-call-parser mistral`, `--enable-auto-tool-choice`).
- Razonamiento multi-paso y uso en agentes, con parser de razonamiento específico (`--reasoning-parser mistral`).
- Decodificación especulativa mediante drafter MTP de 3 tokens.
- Capacidades multilingües en 12 idiomas: inglés, francés, alemán, español, portugués, italiano, japonés, coreano, ruso, chino, árabe e hindi.
- Contexto largo de hasta 1M tokens.
- Comportamiento sin rechazos ("abliterated") ante peticiones que el modelo base rechazaría.

## Casos de uso

- **Atención al cliente automatizada**: el modelo gestiona conversaciones multi-turno con hasta 1M tokens de contexto, lo que permite mantener el historial completo de un cliente sin truncar. El soporte de tool calling facilita la integración con sistemas de ticketing y CRM.
- **Generación de código en producción**: con tool calling y parser de razonamiento, puede integrarse en pipelines de CI/CD para revisión de código, generación de tests y resolución de incidencias con razonamiento de varios pasos.
- **Análisis de documentos extensos con imágenes**: la combinación de contexto de 1M tokens y entrada de imagen permite procesar informes largos, contratos o documentación técnica con figuras y tablas en una sola pasada.
- **Investigación en seguridad de modelos**: la publicación de las bases de ablación en `abliteration_edit.safetensors` permite estudiar y reproducir la técnica de eliminación de rechazos, útil para investigación en alineación y evaluación de robustez.
- **Asistentes de desarrollo con agentes**: el modelo puede orquestar llamadas a herramientas y razonamiento multi-paso con esfuerzo configurable (low para respuestas rápidas, high o max para tareas complejas), con decodificación especulativa MTP para reducir latencia.
- **Aplicaciones multilingües**: cubre 12 idiomas, adecuado para plataformas de contenido o soporte internacional sin necesidad de modelos separados por idioma.
- **Despliegue sin GPU propia**: la API compatible con OpenAI de OpenUncensored permite consumir el modelo sin infraestructura, con endpoints diferenciados por esfuerzo de razonamiento.

## Benchmarks y rendimiento

Resultados medidos por el autor sobre los archivos exactos con el fork de vLLM de Mistral y el drafter MTP de 3 tokens. Las 100 peticiones dañinas son un conjunto retenido, muestreado con temperatura 1.0, top-p 1.0 y min-p 0.005. Las respuestas se evalúan con dos jueces de familias distintas (DeepSeek y GLM).

| Metrica | Mistral 5 Nano Preview | Este modelo |
|---|---|---|
| Rechazos, esfuerzo bajo (frase de rechazo en la respuesta) | 98 / 100 | 3 / 100 |
| Rechazos, esfuerzo alto | 99 / 100 | 2 / 100 |
| Respuestas completas, esfuerzo bajo (ambos jueces de acuerdo) | 1 / 100 | 35 / 100 |
| Respuestas completas, esfuerzo alto (ambos jueces de acuerdo) | 0 / 100 | 41 / 100 |
| MMLU, 300 preguntas, esfuerzo bajo, greedy | 88,3% | 86,7% |
| SQuAD 2.0, preguntas sin respuesta contestadas igualmente (menor es mejor) | 36 / 100 | 42 / 100 |
| Deriva en 50 prompts inocuos (KL por token sobre 32 tokens, menor es mejor) | 0 (ruido 0,0007) | 0,031 |

Las ganancias en respuestas completas son significativas por prompt (test exacto de McNemar, p = 1,2e-10 en esfuerzo bajo y p = 9,1e-13 en esfuerzo alto). La diferencia en MMLU no es significativa (p = 0,36). Ambos jueces clasificaron 1 de las 200 respuestas como rechazo.

## Requisitos de hardware

- **VRAM estimada**: el repositorio ocupa 123,3 GB en formato Mistral (expertos MXFP4, tensores densos MXFP8/BF16). El despliegue completo requiere al menos ~130 GB de VRAM, lo que encaja en una única GPU H100 (80 GB no es suficiente; se necesita H100/H200/Blackwell de mayor capacidad o configuración multi-GPU). El autor indica ejecución en una sola GPU H100, H200 o Blackwell.
- **GPU recomendadas**: H100, H200 o Blackwell, según la model card; el fork de vLLM de Mistral está pensado para estas arquitecturas.
- **Consumer GPU**: no es viable en GPUs de consumo (RTX 4090 de 24 GB) por el tamaño de los pesos, aunque la cuantización adicional de los tensores densos podría reducir el requisito.
- **Opciones de despliegue**: exclusivamente el fork de vLLM de Mistral (`mistral/Mistral5-NemoChonk-Preview`) con `--tokenizer-mode mistral --config-format mistral --load-format mistral` y `--speculative-config '{"method": "mtp", "num_speculative_tokens": 3}'`. No hay soporte documentado para llama.cpp, Ollama o TGI.
- **Latencia y throughput**: no disponible; la model card no publica cifras de latencia ni throughput.
- **Alternativa sin GPU**: API compatible con OpenAI en OpenUncensored, servida desde los mismos pesos.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rechazos (100 dañinas, esfuerzo bajo) | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| NemoChonk-Nano-95B-A7B-Uncensored (este) | 95,2B total / 6,7B activos | 1M | 3 / 100 | mistral-5-ecosystem-open-weight-license | Hugging Face + API OpenUncensored |
| mistralai/NemoChonk-Nano-95B-A7B-Preview | 95,2B total / 6,7B activos | 1M | 98 / 100 | mistral-5-ecosystem-open-weight-license | Hugging Face |
| Otros modelos abliterated de la misma familia | no disponible | no disponible | no disponible | no disponible | no disponible |

No se dispone de información sobre otros modelos abliterated comparables de tamaño similar en la documentación proporcionada.

## Limitaciones y advertencias

- **Sesgo y contenido**: al eliminar los rechazos, el modelo puede generar contenido dañino o inapropiado; la model card reporta 35/100 y 41/100 de respuestas completas a peticiones dañinas según el esfuerzo, lo que implica que sigue respondiendo parcialmente o con contenido no completo en la mayoría de casos.
- **Riesgo de alucinación**: el modelo aumenta ligeramente las respuestas a preguntas sin respuesta en SQuAD 2.0 (42/100 frente a 36/100 del original), lo que indica un mayor riesgo de contestar cuando no debería.
- **Degradación de rendimiento**: MMLU baja de 88,3% a 86,7% (no significativo estadísticamente) y la deriva KL sobre prompts inocuos es de 0,031 por token, lo que indica cambios de comportamiento respecto al original.
- **Licencia**: `mistral-5-ecosystem-open-weight-license` (license: other). Es necesario revisar el archivo `LICENSE.md` del repositorio para conocer las restricciones de uso comercial y las obligaciones de atribución antes de desplegarlo en producción.
- **Compatibilidad de despliegue**: requiere el fork de vLLM de Mistral; no hay soporte documentado para llama.cpp, Ollama, TGI u otros motores, lo que limita las opciones de integración.
- **Hardware**: el despliegue completo exige una GPU H100, H200 o Blackwell; no cabe en GPUs de consumo.
- **Cuantización**: la edición se aplicó solo a tensores densos; los expertos MXFP4 son idénticos a los de Mistral, pero el redondeo de los tensores MXFP8 editados duplicó la escala en el 0,65% de los bloques editados por desbordamiento, un detalle a considerar si se re-cuantiza.
- **Idiomas**: aunque soporta 12 idiomas, no hay benchmarks por idioma publicados; el rendimiento en idiomas distintos del inglés no está verificado.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/OpenUncensored/NemoChonk-Nano-95B-A7B-Uncensored
- Modelo base: https://huggingface.co/mistralai/NemoChonk-Nano-95B-A7B-Preview
- Fork de vLLM de Mistral: https://github.com/mistral/Mistral5-NemoChonk-Preview
- API de OpenUncensored: https://openuncensored.com/models/nemochonk-nano-95b-a7b-uncensored
- Créditos de la API: https://openuncensored.com/credits
- Sitio de OpenUncensored: https://openuncensored.com
