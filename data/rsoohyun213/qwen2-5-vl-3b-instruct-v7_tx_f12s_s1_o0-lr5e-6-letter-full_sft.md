# rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_S1_o0-lr5e-6-letter-full_SFT

## Resumen

`rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_S1_o0-lr5e-6-letter-full_SFT` es un ajuste fino por supervisión (SFT) del modelo multimodal Qwen2.5-VL-3B-Instruct, desarrollado por Qwen (Alibaba) y publicado por el usuario rsoohyun213 en Hugging Face. El nombre del repositorio y del run de Weights & Biases (`spatial_reasoning@SFT-full`) apuntan a un entrenamiento orientado a razonamiento espacial sobre pares imagen-texto, aunque la model card no documenta el dataset utilizado.

El modelo conserva la arquitectura y el pipeline `image-text-to-text` del base, por lo que hereda las capacidades de visión, comprensión de documentos y generación de texto del Qwen2.5-VL-3B-Instruct original. Se trata de un experimento de investigación con 0 descargas y 0 likes en el momento de la consulta, sin licencia declarada de forma explícita y sin resultados de evaluación publicados.

Su relevancia es limitada fuera del contexto del experimento: es un checkpoint intermedio de un pipeline de SFT con TRL, útil como referencia para reproducir el ajuste o como punto de partida para quien investigue razonamiento espacial con modelos de visión-lenguaje de 3B.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer multimodal (Qwen2.5-VL, vision-language) |
| Parametros totales | No disponible (el recuento de parametros del repo no esta verificado; el base se denomina 3B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | No disponible |
| Licencia | No disponible (la model card incluye el campo `licence: license` sin concretar) |
| Formato de pesos | safetensors (libreria transformers) |

## Arquitectura y entrenamiento

El modelo parte de `Qwen/Qwen2.5-VL-3B-Instruct`, un transformer multimodal de la familia Qwen2.5-VL que procesa imagen y texto conjuntamente y genera texto. El ajuste se realizó con SFT mediante TRL 1.3.0, sobre Transformers 4.57.6, PyTorch 2.8.0+cu128, Datasets 4.8.5 y Tokenizers 0.22.2.

El identificador del run (`v6+s2_exp+s4_exp2+s5_exp1_only_blocks_ver7_tx_F12s_S1_o0_cfalse_g1_lr5e-6_letter@full_SFT`) sugiere una combinación de experimentos previos, entrenamiento solo de ciertos bloques, learning rate de 5e-6 y un ajuste "full SFT". No se documentan el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO. Tampoco se describen innovaciones técnicas propias más allá del ajuste fino.

## Capacidades

- Generación de texto e image-text-to-text: el pipeline declarado es `image-text-to-text`, con soporte de entrada de imágenes y texto.
- Razonamiento espacial: el run de entrenamiento se denomina `spatial_reasoning@SFT-full`, lo que indica que el ajuste se orientó a tareas de razonamiento sobre relaciones espaciales en imágenes.
- Conversación multi-turno: los tags incluyen `conversational`, heredado del formato instruct del base.
- Compatibilidad con endpoints: los tags `text-generation-inference` y `endpoints_compatible` indican que puede servirse con TGI.
- Capacidades heredadas del base Qwen2.5-VL-3B-Instruct (visión, documentos, tool calling) no están verificadas en este checkpoint concreto.
- No se documentan modos de pensamiento (etiquetas think), audio ni otras capacidades especiales.

## Casos de uso

- Investigación en razonamiento espacial: el modelo sirve como checkpoint de referencia para reproducir experimentos de SFT sobre tareas de relaciones espaciales entre objetos en imágenes, dado que el run de entrenamiento está etiquetado como `spatial_reasoning`.
- Evaluación de pipelines de SFT con TRL: al estar generado con TRL 1.3.0 y versiones concretas de Transformers y PyTorch, es útil para validar reproducibilidad de recetas de ajuste fino multimodal.
- Prototipado de asistentes visuales en local: con 3B de parámetros del base, puede desplegarse en una GPU consumer para pruebas de descripción de imágenes y preguntas sobre escenas.
- Generación de descripciones estructuradas de imágenes: uso como base para tareas de captioning o VQA en entornos de investigación con datasets propios.
- Punto de partida para ajustes posteriores: al ser un SFT parcial sobre Qwen2.5-VL-3B-Instruct, puede servir como inicialización para nuevos experimentos de dominio.
- Servicio mediante TGI: los tags `text-generation-inference` y `endpoints_compatible` permiten levantarlo con TGI para pruebas de integración con APIs compatibles con endpoints.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada: no disponible de forma verificada. El tamaño del repo es de 75,1 GB, lo que sugiere que contiene múltiples artefactos de entrenamiento (checkpoints intermedios, optimizador) y no solo los pesos finales; no debe inferirse el tamaño de los pesos a partir de ese dato.
- GPU recomendadas: no disponible en la información proporcionada.
- Cabe en GPU consumer: no verificable con los datos disponibles; el base se denomina 3B, pero no se confirma el tamaño real de los pesos de este checkpoint.
- Opciones de despliegue: transformers (pipeline `text-generation`), text-generation-inference (TGI) y endpoints compatibles, según los tags del repositorio.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Este checkpoint (SFT de Qwen2.5-VL-3B-Instruct) | No verificado (base 3B) | No disponible | No disponible | Hugging Face, 0 descargas |
| Qwen/Qwen2.5-VL-3B-Instruct | 3B (denominacion del base) | No disponible en la informacion | No disponible en la informacion | Modelo base oficial en Hugging Face |
| Alternativas multimodales de ~3B | No disponible | No disponible | No disponible | No disponible |

No se dispone de datos de rendimiento de este checkpoint que permitan una comparativa cuantitativa con alternativas.

## Limitaciones y advertencias

- Licencia no declarada de forma explícita: la model card incluye `licence: license` sin especificar términos, lo que impide confirmar el uso comercial.
- Sin resultados de evaluación: no hay benchmarks ni métricas que validen el efecto del SFT sobre el modelo base.
- Riesgo de alucinación: inherente a los modelos de visión-lenguaje; no hay evaluación publicada que lo cuantifique en este checkpoint.
- Dataset de entrenamiento no documentado: se desconoce la composición, el idioma y el posible sesgo introducido por el ajuste.
- Idiomas no declarados: no se especifica qué lenguas soporta tras el SFT.
- Repositorio de gran tamaño (75,1 GB): puede incluir checkpoints intermedios y artefactos de entrenamiento; conviene revisar los archivos antes de descargar.
- Checkpoint experimental con 0 descargas y 0 likes: no hay evidencia de uso en producción ni de mantenimiento.
- El recuento de parámetros del repositorio no está verificado; no debe asumirse el tamaño de pesos ni la VRAM necesaria a partir de él.

## Enlaces

- Hugging Face: https://huggingface.co/rsoohyun213/Qwen2.5-VL-3B-Instruct-v7_tx_F12s_S1_o0-lr5e-6-letter-full_SFT
- Modelo base: https://huggingface.co/Qwen/Qwen2.5-VL-3B-Instruct
- Run de Weights & Biases: https://forge.coreweave.com/wandb/joyhyun/spatial_reasoning%40SFT-full/runs/dxzwfvhg
- TRL: https://github.com/huggingface/trl
