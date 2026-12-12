# Xylolabs/LTX-2.5-Text-Encoder-Tenstorrent-Tensix-BFP8

## Resumen

LTX-2.5-Text-Encoder-Tenstorrent-Tensix-BFP8 es un componente cuantizado del codificador de texto del modelo de generación de vídeo LTX-2.5 de Lightricks, adaptado por Xylolabs para ejecutarse sobre aceleradores Tenstorrent mediante la pila de software TT-NN (Tensix). No se trata de un modelo generativo autónomo, sino de una pieza extraída del pipeline image-to-video original y recomprimida con formatos de coma flotante por bloques (block floating point) propios del hardware Tensix: `bfloat8_b` y `bfloat4_b` con bloques de 32 elementos (`block0`).

El problema que resuelve es la portabilidad del codificador de texto de LTX-2.5 a hardware no NVIDIA. Los pipelines de difusión para vídeo dependen de un text encoder que transforma el prompt en embeddings condicionantes; ejecutarlo en GPUs convencionales limita el despliegue en clústeres con aceleradores Tenstorrent. Esta conversión permite mantener el encoder en memoria del dispositivo con un peso de repositorio de 26,9 GB y precisión reducida por bloques.

Es relevante ahora porque la familia LTX-2.5 (con referencia arXiv:2601.03233) está orientada a generación de vídeo de alta fidelidad y los esfuerzos de cuantización específicos por acelerador son escasos. La ficha se centra en lo que la información disponible permite afirmar; muchos detalles técnicos del encoder original y de los resultados de la conversión no están publicados en la model card.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Componente de codificador de texto del pipeline LTX-2.5, adaptado a TT-NN (Tensix); arquitectura interna del encoder no detallada en la informacion disponible |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE segun la informacion disponible) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | block floating point `bfloat8_b` y `bfloat4_b`, bloques de 32 elementos (`block0`) sobre Tensix |
| Idiomas soportados | no disponible |
| Licencia | ltx-2.x-community-license-agreement (acceso restringido, requiere aceptar condiciones) |
| Formato de pesos | pesos PyTorch (libreria pytorch) con cuantizacion TT-NN; repo de 26,9 GB |

## Arquitectura y entrenamiento

La informacion disponible describe este repositorio como un componente (`component`) del modelo base Lightricks/LTX-2.5, no como un modelo entrenado de novo. El autor, Xylolabs, ha realizado una conversion de los pesos del text encoder al formato de coma flotante por bloques que consumen los núcleos Tensix de Tenstorrent a través de TT-NN. Los tipos `bfloat8_b` y `bfloat4_b` comparten exponente por bloque de 32 valores, lo que reduce el coste de almacenamiento y de cómputo en matriz a costa de precisión frente a bfloat16.

No se detallan en la informacion proporcionada el número de tokens de entrenamiento, la composición del dataset, ni si hubo etapas de RLHF o DPO; esos datos pertenecen al modelo base LTX-2.5 y no se reproducen aquí. Tampoco se especifica la arquitectura interna del encoder (número de capas, dimensión oculta, mecanismo de atención) ni el proceso exacto de calibración empleado para fijar los exponentes de bloque. La referencia arXiv:2601.03233 aparece como tag y probablemente documenta el modelo base, pero su contenido no está incluido en la información disponible.

## Capacidades

- Codificacion de prompts de texto en embeddings condicionantes para el pipeline image-to-video de LTX-2.5.
- Ejecucion sobre aceleradores Tenstorrent mediante TT-NN, con pesos en `bfloat8_b` y `bfloat4_b`.
- Integracion como componente dentro de un pipeline de difusion para video; no genera video por si mismo.
- No se documentan en la informacion disponible capacidades de tool calling, agentes, razonamiento multi-paso, vision, audio ni modo thinking.
- Cobertura multilingue: no disponible.

## Casos de uso

- Despliegue de LTX-2.5 en infraestructura Tenstorrent: el encoder se carga en el acelerador Tensix y se invoca desde el pipeline de difusion para convertir prompts en embeddings, evitando depender de GPUs NVIDIA para esta etapa.
- Servicio de generacion de video image-to-video en clústeres con mezcla de hardware: al mantener el text encoder en TT-NN, se puede reservar la GPU para los pasos de denoising y usar Tenstorrent para la codificación de texto.
- Experimentacion con cuantizacion por bloques: sirve como referencia práctica para evaluar el impacto de `bfloat8_b` y `bfloat4_b` en la calidad del condicionamiento textual frente a bfloat16.
- Pipelines por lotes de prompts largos: al ser un componente separado, permite precomputar embeddings de un conjunto de prompts y reutilizarlos en múltiples generaciones de video.
- Investigacion en eficiencia de aceleradores: útil para medir throughput y latencia del encoder en Tensix y comparar con la ejecución en GPU.
- Integracion en herramientas de autoría de video: un estudio o producto que ya use LTX-2.5 puede sustituir el encoder original por esta versión para reducir requisitos de memoria en el dispositivo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- Hardware objetivo: aceleradores Tenstorrent con núcleos Tensix y pila TT-NN; no está pensado para ejecución directa en GPU convencional sin reconversión.
- VRAM: no aplica en el sentido de GPU; el repositorio ocupa 26,9 GB, por lo que el dispositivo Tenstorrent debe disponer de memoria suficiente para alojar los pesos cuantizados y las activaciones del encoder.
- GPU recomendadas: no disponible; el formato de pesos es específico de Tensix.
- Compatibilidad con GPU de consumo: no disponible; no se documenta una ruta de ejecución en RTX 4090 u otras consumer GPU.
- Opciones de despliegue: TT-NN / TT-Metalium sobre Tenstorrent; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/LTX-2.5-Text-Encoder-Tenstorrent-Tensix-BFP8 | Componente text encoder cuantizado para Tenstorrent | no disponible | no disponible | ltx-2.x-community-license-agreement | Acceso restringido en Hugging Face |
| Lightricks/LTX-2.5 (modelo base) | Pipeline image-to-video completo | no disponible | no disponible | ltx-2.x-community-license-agreement | Hugging Face |
| Encoder de texto original de LTX-2.5 en bfloat16 | Componente text encoder sin cuantizar | no disponible | no disponible | ltx-2.x-community-license-agreement | Incluido en el modelo base |

No se dispone de datos de rendimiento ni de especificaciones detalladas de las alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion `bfloat8_b` y, especialmente, `bfloat4_b` con bloques de 32 puede degradar la fidelidad de los embeddings y, por tanto, la adherencia del video generado al prompt; no se documenta la magnitud de esa pérdida.
- Es un componente, no un modelo autónomo: requiere el resto del pipeline LTX-2.5 para producir video.
- Dependencia fuerte del ecosistema Tenstorrent (TT-NN, Tensix); la portabilidad a otros aceleradores no está soportada según la información disponible.
- Licencia `ltx-2.x-community-license-agreement` con acceso restringido: es necesario aceptar condiciones en Hugging Face y revisar las cláusulas de uso comercial antes de desplegarlo en producción.
- No se documentan sesgos, riesgo de alucinación ni cobertura idiomática del encoder; estos aspectos deben evaluarse sobre el modelo base.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, por lo que no hay evidencia comunitaria de validación.
- No se especifican requisitos mínimos de memoria del dispositivo Tenstorrent ni versiones de TT-NN compatibles.

## Enlaces

- Hugging Face: https://huggingface.co/Xylolabs/LTX-2.5-Text-Encoder-Tenstorrent-Tensix-BFP8
- Modelo base: https://huggingface.co/Lightricks/LTX-2.5
- Referencia arXiv citada en los tags: https://arxiv.org/abs/2601.03233
