# StuartRiffle/GLM-5.3-Flash-Flashbang

## Resumen

GLM-5.3-Flash-Flashbang es un paquete de pesos redistribuido del modelo GLM-5.3-Flash de Z.ai (zai-org), preparado específicamente para el motor de inferencia Flashbang, un servidor de modelos local compatible con la API de OpenAI y orientado a NVIDIA GPUs con muchos agentes concurrentes. No se trata de un modelo nuevo entrenado por el autor, sino de una conversión de los GGUF cuantizados de ggml-org (Q2_K_S, Q2_K y Q4_K) a un formato propio: un ZIP sin comprimir que contiene los bytes de los tensores tal cual, la capa MTP (aún no ejecutada), el codificador de visión, el tokenizador y la plantilla de chat.

El paquete añade dos componentes relevantes: un drafter DFlash2 de incoai convertido a Q8_0 para decodificación especulativa, y una abliteración comunitaria de huihui-ai aplicada como ediciones de pocos MB sobre los pesos originales, que elimina la dirección de rechazo en la salida de atención y en el experto compartido de las capas 15 a 36. Esta abliteración está desactivada por defecto y, cuando se activa, el modelo pierde sus salvaguardas integradas.

Su relevancia es acotada: es un artefacto de despliegue para un motor concreto, no un modelo publicable de forma general. La licencia es MIT y el tamaño del repositorio es de 892,1 GB, lo que refleja la suma de las tres cuantizaciones y componentes auxiliares.

## Especificaciones técnicas

| Parámetro | Valor |
|---|---|
| Arquitectura | Transformer con mezcla de expertos (MoE), inferida de las referencias a expertos enrutados y experto compartido; no disponible el detalle exacto |
| Parámetros totales | No disponible |
| Parámetros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantización | Q2_K_S, Q2_K, Q4_K (GGUF de origen); drafter DFlash2 en Q8_0 |
| Idiomas soportados | No disponible |
| Licencia | MIT (pesos bajo la licencia del modelo base; drafter bajo Apache-2.0) |
| Formato de pesos | Paquete Flashbang (ZIP sin comprimir con tensores GGUF, MTP, vision encoder, tokenizador y chat template); no es GGUF estándar |

## Arquitectura y entrenamiento

El modelo base GLM-5.3-Flash es un transformer con mezcla de expertos (MoE) que incluye un experto compartido y expertos enrutados, según se deduce de la descripción de la abliteración, que actúa sobre la salida de atención y el experto compartido de las capas 15 a 36 dejando intactos los expertos enrutados. El paquete incluye además una capa MTP (multi-token prediction), presente pero no ejecutada en el momento de la publicación, y un codificador de visión, lo que indica capacidades multimodales en el modelo base. No se dispone de datos sobre el número de tokens de entrenamiento, la composición del dataset ni si se aplicaron técnicas de RLHF o DPO.

La innovación técnica del paquete es la integración de un drafter DFlash2 (revisión 6cc6c481 de incoai/GLM-5.3-Flash-DFlash2) para decodificación especulativa, que Flashbang usa por defecto con la opción `dflash`. La abliteración se implementa como ediciones de pocos MB aplicadas en tiempo de ejecución por Flashbang (versiones posteriores a 0.11.0) cuando el ajuste `abliterated` está activo.

## Capacidades

- Generación de texto y razonamiento, heredadas del modelo base GLM-5.3-Flash.
- Capacidad multimodal: el paquete incluye el codificador de visión.
- Decodificación especulativa mediante el drafter DFlash2, activada por defecto en Flashbang.
- Modo de pensamiento (thinking) del modelo base; la model card menciona pruebas con "thinking off".
- Compatibilidad con la API de OpenAI a través del servidor Flashbang.
- Modo abliterado opcional que elimina los rechazos integrados (requiere moderación propia).
- Soporte de tool calling, agentes y multi-step reasoning: no disponible en la información proporcionada.

## Casos de uso

- Servidor local compatible con OpenAI para muchos agentes concurrentes: Flashbang está diseñado para throughput con agentes simultáneos, y este paquete permite desplegar GLM-5.3-Flash en ese motor sin conversión manual.
- Despliegue en GPUs NVIDIA con VRAM limitada: las cuantizaciones Q2 y Q3 permiten ejecutar el modelo en configuraciones donde Q4 no cabría, a costa de calidad.
- Inferencia multimodal local: el codificador de visión incluido permite procesar imágenes junto con texto en un entorno local.
- Aceleración por decodificación especulativa: el drafter DFlash2 en Q8_0 reduce la latencia de generación en el motor Flashbang sin configuración adicional.
- Investigación sobre abliteración: el paquete permite comparar el comportamiento del modelo original frente al abliterado activando o desactivando el ajuste, con la métrica de la model card (99 rechazos de 100 peticiones dañinas con la abliteración desactivada frente a 11 con ella activada, en Q2 y sin thinking).
- Evaluación de cuantizaciones: al incluir Q2_K_S, Q2_K y Q4_K del mismo modelo base, sirve para medir el impacto de la cuantización en tareas concretas.
- Integración en pipelines de agentes con API OpenAI: al ser compatible con esa API, puede sustituir a un endpoint remoto en entornos con requisitos de privacidad de datos.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La única métrica proporcionada es la tasa de rechazo de la abliteración: de 100 peticiones dañinas del split de test de mlabonne/harmful_behaviors, el Q2 rechazó 99 con la abliteración desactivada y 11 con ella activada (thinking off).

## Requisitos de hardware

- VRAM estimada: no disponible de forma explícita; el repositorio completo ocupa 892,1 GB, pero cada cuantización se descarga por separado. Las variantes Q2 y Q3 están pensadas para reducir el requisito de VRAM frente a Q4.
- GPU recomendadas: NVIDIA, requisito del motor Flashbang; no se especifican modelos concretos.
- Compatibilidad con GPU de consumo: no disponible.
- Opciones de despliegue: exclusivamente Flashbang (instalador en Windows en su página de releases); llama.cpp y otros motores no pueden cargar estos paquetes.
- Latencia y throughput: no disponibles; el drafter DFlash2 está orientado a reducir la latencia mediante decodificación especulativa.

## Comparativa con modelos similares

| Modelo | Parámetros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| GLM-5.3-Flash-Flashbang (este) | No disponible | No disponible | Sin benchmarks publicados | MIT | Paquete Flashbang, 892,1 GB de repo |
| zai-org/GLM-5.3-Flash | No disponible | No disponible | No disponible | No disponible | Hugging Face |
| ggml-org/GLM-5.3-Flash-GGUF | No disponible | No disponible | No disponible | No disponible | GGUF estándar, compatible con llama.cpp |
| incoai/GLM-5.3-Flash-DFlash2 | No disponible | No disponible | No disponible | Apache-2.0 | Drafter para decodificación especulativa |

La diferencia principal frente a los GGUF de ggml-org es el formato y el motor: este paquete solo funciona en Flashbang y añade el drafter y la abliteración como ediciones aplicables en tiempo de ejecución.

## Limitaciones y advertencias

- El paquete no es un GGUF estándar: llama.cpp y otros motores no pueden cargarlo; requiere Flashbang.
- La abliteración, cuando se activa, elimina las salvaguardas integradas y el modelo responde a la mayoría de peticiones dañinas (11 rechazos de 100 frente a 99 sin ella); solo debe usarse con moderación propia.
- La capa MTP está incluida pero no se ejecuta.
- No hay datos sobre sesgos, riesgo de alucinación, idiomas soportados ni longitud de contexto en la información disponible.
- El repositorio es muy grande (892,1 GB) al acumular tres cuantizaciones y componentes auxiliares.
- Licencia MIT para los pesos, pero el drafter DFlash2 está bajo Apache-2.0 y la abliteración bajo la licencia del modelo base; conviene revisar las condiciones de cada componente.
- El modelo tiene 0 descargas y 1 like en el momento de la consulta, lo que indica una validación comunitaria mínima.
- El autor no es el desarrollador del modelo base; es un redistribuidor para un motor concreto.

## Enlaces

- Hugging Face: https://huggingface.co/StuartRiffle/GLM-5.3-Flash-Flashbang
- Modelo base: https://huggingface.co/zai-org/GLM-5.3-Flash
- GGUF de origen: https://huggingface.co/ggml-org/GLM-5.3-Flash-GGUF
- Drafter DFlash2: https://huggingface.co/incoai/GLM-5.3-Flash-DFlash2
- Abliteración comunitaria: https://huggingface.co/huihui-ai/Huihui-GLM-5.3-Flash-abliterated-GGUF
- Motor Flashbang: https://github.com/StuartRiffle/Flashbang
- Releases de Flashbang: https://github.com/StuartRiffle/Flashbang/releases
- Dataset de evaluación de la abliteración: https://huggingface.co/datasets/mlabonne/harmful_behaviors
