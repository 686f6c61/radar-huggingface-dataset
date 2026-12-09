# tezan/Qwen3-0.6B-News-Summarizer-LiteRT

## Resumen

Qwen3-0.6B-News-Summarizer-LiteRT es un ajuste fino del modelo Qwen3-0.6B de Alibaba, especializado en resumen de articulos de noticias y empaquetado en formato LiteRT-LM para inferencia en dispositivo (Android, iOS, escritorio y web). Lo desarrolla el usuario tezan y se distribuye con licencia Apache 2.0. Su proposito es ofrecer resumenes de noticias en ingles con un coste computacional minimo y sin dependencia de la nube.

El modelo parte de los pesos de unsloth/Qwen3-0.6B, sobre los que se aplico un ajuste fino con LoRA mediante Unsloth. Los adaptadores se fusionaron en los pesos base en fp32 y posteriormente se convirtieron con litert-torch 0.10.0 y se empaquetaron con litert-lm-builder. El resultado son dos artefactos: una version con cuantizacion dinamica int8 de unos 630 MB, recomendada para telefonos, y una version fp16 de unos 1,2 GB.

La relevancia de esta ficha radica en su enfoque on-device: con solo 0,6 mil millones de parametros y una ventana de contexto de 2048 tokens, esta pensado para ejecutarse en hardware movil sin GPU dedicada. No obstante, es un modelo de nicho, con cero descargas y cero likes en el momento de la consulta, y sin benchmarks publicados.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (base Qwen3-0.6B), ajustado con LoRA y convertido a LiteRT-LM |
| Parametros totales | 0,6 mil millones (modelo base Qwen3-0.6B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | 2048 tokens (prefill hasta 1024) |
| Tipos de cuantizacion | int8 dinamica (~630 MB) y fp16 (~1,2 GB) |
| Idiomas soportados | ingles (en) |
| Licencia | Apache 2.0 |
| Formato de pesos | .litertlm (LiteRT-LM); existe version GGUF en repo separado |
| Tamano del repo | 1,8 GB |
| Pipeline | summarization |
| Libreria | litert-lm |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer decoder-only de Qwen3-0.6B. Sobre esa base se aplico un ajuste fino supervisado con LoRA usando la libreria Unsloth, orientado a la tarea de resumen de noticias en ingles. Los adaptadores LoRA se fusionaron en los pesos base en fp32, tras lo cual el modelo se convirtio con litert-torch 0.10.0 y se empaqueto con litert-lm-builder para producir los archivos .litertlm.

La model card no detalla el volumen de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO. Tampoco se especifica la innovacion tecnica mas alla del propio pipeline de conversion a LiteRT-LM. El tokenizador y la plantilla de chat en modo no-thinking van incluidos en el paquete.

## Capacidades

- Generacion de texto orientada a resumen de articulos de noticias en ingles.
- Modo no-thinking: la plantilla de chat incluida no emplea etiquetas think.
- Inferencia on-device en Android, iOS, escritorio y web mediante LiteRT-LM.
- Ejecucion local sin conexion a la nube.
- Soporte de conversacion multi-turno a traves de la API de engine/conversation de litert-lm.
- No se documenta soporte de tool calling, function calling, agentes, vision, audio ni capacidades multilingues mas alla del ingles.

## Casos de uso

- Resumen de noticias en aplicaciones moviles: el modelo puede ejecutarse en el propio telefono con la version int8 de 630 MB, generando resumenes sin enviar el texto a un servidor y preservando la privacidad del contenido.
- Lectores de RSS o agregadores de noticias: integracion en una app de escritorio o web que resuma cada articulo al vuelo, aprovechando la ventana de 2048 tokens para articulos de extension moderada.
- Asistentes de lectura offline: aplicaciones que funcionan sin conectividad, por ejemplo en entornos con red limitada, donde el resumen se genera localmente.
- Preprocesado de boletines y alertas: resumir comunicados o alertas de organismos publicos antes de mostrarlos en un panel o notificacion.
- Prototipado rapido de funciones de resumen: gracias a la licencia Apache 2.0 y a la API sencilla de litert-lm, sirve para validar una funcionalidad de resumen en dispositivo antes de invertir en un modelo mayor.
- Filtrado y triaje de contenido: resumir titulares y cuerpos de noticias para clasificar o priorizar articulos en un pipeline editorial automatizado.
- Educacion y demostraciones: ejemplo ligero para ensenar tecnicas de ajuste fino con LoRA y despliegue on-device con LiteRT-LM.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: la version int8 ocupa unos 630 MB en disco y requiere un espacio similar en memoria; la version fp16 ronda los 1,2 GB.
- GPU recomendadas: no se especifican; el modelo esta disenado para CPU y aceleradores moviles (NPU/GPU integrada en Android e iOS) mediante LiteRT-LM.
- Cabe en GPU de consumo: si, cualquier GPU con al menos 2 GB de memoria libre puede alojar la version fp16; la int8 es apta para telefonos de gama media.
- Opciones de despliegue: LiteRT-LM (litert-lm run o API Python litert_lm); existe una version GGUF en repo separado para su uso con llama.cpp u Ollama.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Qwen3-0.6B-News-Summarizer-LiteRT | 0,6 B | 2048 | Apache 2.0 | .litertlm, GGUF | Ajuste fino para resumen de noticias, on-device |
| Qwen3-0.6B (base) | 0,6 B | no disponible en esta ficha | Apache 2.0 | safetensors, GGUF | Modelo generalista sin ajuste para resumen |
| Qwen3-0.6B-News-Summarizer-GGUF | 0,6 B | no disponible | Apache 2.0 | GGUF | Misma base y ajuste, empaquetado para llama.cpp |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Solo soporta ingles; no se documenta capacidad multilingue.
- Ventana de contexto limitada a 2048 tokens, con prefill de hasta 1024, lo que restringe articulos largos.
- Riesgo de alucinacion inherente a un modelo de 0,6 mil millones de parametros; los resumenes pueden omitir matices o introducir datos incorrectos.
- No se han publicado evaluaciones de sesgo ni de calidad; se desconoce el comportamiento en dominios alejados del periodismo.
- El ajuste fino se realizo sobre un dataset no documentado, por lo que la cobertura tematica es incierta.
- Licencia Apache 2.0 permite uso comercial, pero el autor no ofrece garantias ni soporte.
- Modelo de nicho con cero descargas y cero likes; no hay evidencia de uso en produccion.
- El pipeline declarado es summarization; no esta pensado para tareas generativas generales.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/tezan/Qwen3-0.6B-News-Summarizer-LiteRT
- Version GGUF: https://huggingface.co/tezan/Qwen3-0.6B-News-Summarizer-GGUF
- Modelo base: https://huggingface.co/unsloth/Qwen3-0.6B
- Repositorio Unsloth: https://github.com/unslothai/unsloth
- Repositorio LiteRT-LM: https://github.com/google-ai-edge/LiteRT-LM
