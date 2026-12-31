# Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4

## Resumen
Este repositorio contiene una cuantización en formato block-floating-point de 4 bits (`bfloat4_b`, BFP4) del modelo Qwen3.6-35B-A3B en su variante "Uncensored-HauhauCS-Aggressive", preparada por Xylolabs para ejecutarse sobre aceleradores Tenstorrent mediante la pila Tensix (`tt-metal`/`ttnn`). El modelo original es un MoE de la familia Qwen3.6 con 35B de parámetros totales y 3B activos, orientado a generación de texto y a pipelines image-text-to-text.

La pieza diferencial es el back-end de ejecución: los pesos se reorganizan y empaquetan en bloques de precisión BFP4 pensados para el hardware Tensix, no para GPU convencional. El modelo base ha sido además "uncensored", es decir, con el ajuste de rechazo reducido o eliminado por la comunidad, lo que cambia el perfil de seguridad y las implicaciones legales respecto al modelo oficial Qwen.

Es relevante ahora porque interesa evaluar alternativas a CUDA para servir modelos MoE de tamaño medio-grande con cuantización agresiva. Con 1040 descargas y solo 0 likes en el momento de la consulta, se trata de un artefacto muy reciente (creado el 13 de noviembre de 2026) y de acceso restringido: requiere aceptar condiciones en Hugging Face.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer MoE (tipo `qwen3_5_moe`), cuantizado en block-floating-point |
| Parametros totales | 35B (según denominación del modelo base Qwen3.6-35B-A3B) |
| Parametros activos | 3B (según denominación del modelo base) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | BFP4 (`bfloat4_b`, block floating point de 4 bits) |
| Idiomas soportados | no disponible |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors (formato Tensix/BFP4, empaquetado para `ttnn`) |
| Libreria | transformers |
| Pipeline | text-generation / image-text-to-text |
| Tamano del repo | 69,3 GB |
| Acceso | restringido (gated) |
| Descargas / likes | 1040 / 0 |
| Fecha de creacion | 2026-11-13 |
| Ultima actualizacion | 2026-12-29 |

## Arquitectura y entrenamiento
El modelo subyacente es un MoE de la serie Qwen3.6 con 35B de parámetros totales y 3B activos por token, lo que implica que en cada paso de decodificación solo se activa una fracción del total. El repositorio no documenta en la información disponible datos de entrenamiento, número de tokens, composición del dataset, ni si hubo RLHF, DPO o fase de razonamiento.

La capa de cuantización es la aportación técnica del repositorio: cuantización en bloques con formato BFP4 (`bfloat4_b`), es decir, mantisa compartida por bloque con exponente común, orientada a los núcleos Tensix de Tenstorrent y a la API `ttnn`/`tt-metal`. El pipeline `transformers` aparece declarado como etiqueta de librería, pero la finalidad declarada del artefacto es el despliegue en hardware Tenstorrent. No se dispone de información sobre métodos de decodificación especulativa, atención lineal u otras innovaciones auxiliares en este repositorio.

## Capacidades
- Generación de texto conversacional y de continuación de contexto.
- Pipelines `image-text-to-text`, según la etiqueta del repositorio: el modelo base admitiría entrada multimodal de imagen junto a texto; no se detalla la arquitectura de visión.
- Razonamiento y generación de código compatibles con el modelo base Qwen3.6-35B-A3B (no verificables en esta ficha por falta de datos).
- Etiqueta `endpoints_compatible`, que indica compatibilidad con la API de Inference Endpoints de Hugging Face.
- Variante "uncensored": el ajuste de seguridad está reducido o eliminado, por lo que la respuesta a peticiones sensibles no aplica filtros por defecto.
- Soporte multilingüe: no disponible en la información del repositorio.
- No se documenta soporte de tool calling, agentes ni modo de razonamiento extendido en este repositorio.

## Casos de uso
- Despliegue sobre aceleradores Tenstorrent: el artefacto está empaquetado en BFP4 para `ttnn`/`tt-metal`, por lo que su uso principal es servir inferencia en placas Tensix evitando GPU NVIDIA.
- Evaluación comparativa de cuantización BFP4 frente a FP8/INT4 en el mismo modelo base: permite medir la degradación de calidad al bajar de 8 a 4 bits con mantisa compartida en un MoE de 35B.
- Servicio de chat conversacional autoalojado: la variante MoE con 3B activos reduce el coste por token frente a un modelo denso de 35B, útil en despliegues donde el hardware es propio.
- Investigación sobre seguridad y alineación: al ser una variante "uncensored", sirve como contraste en estudios de red-teaming y de eficacia de barreras de seguridad respecto al modelo oficial.
- Aplicaciones de generación de contenido creativo o sin filtros editoriales en entornos controlados: el ajuste reducido evita rechazos en tareas de escritura sensible.
- Prototipado de pipelines image-text-to-text: la etiqueta multimodal permite evaluar entrada de imagen junto con texto en el mismo runtime.
- Experimentación académica con licencia permisiva: Apache-2.0 sobre el artefacto facilita su uso en proyectos de investigación con redistribución.

## Benchmarks y rendimiento
No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware
- El repositorio está destinado a hardware Tenstorrent con núcleos Tensix y la pila `tt-metal`/`ttnn`; no se documenta soporte para GPU NVIDIA, AMD ni Apple Silicon.
- El tamaño del repo es de 69,3 GB, por lo que el espacio en disco necesario para descargar los pesos es de al menos esa cifra.
- No se dispone de cifras verificadas de VRAM ni de memoria de acelerador necesaria; la cuantización BFP4 apunta a un requisito menor que un checkpoint en BF16, pero no se publican medidas.
- No se ha verificado el recuento de parámetros, por lo que no se infiere el tamaño real en memoria de los pesos a partir del nombre del modelo.
- Opciones de despliegue: `tt-metal`/`ttnn` sobre Tenstorrent; la etiqueta `transformers` está presente, pero no se confirma que la carga funcione en `transformers` estándar con GPU. No se documenta compatibilidad con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4 | 35B totales / 3B activos (según nombre) | no disponible | BFP4 (`bfloat4_b`) | apache-2.0 | Gated, HF + Tenstorrent |
| HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive | 35B totales / 3B activos (según nombre) | no disponible | no disponible | no disponible | HF |
| Qwen/Qwen3.6-35B-A3B | 35B totales / 3B activos (según nombre) | no disponible | BF16/FP8 según repo oficial | no disponible | HF |

La diferencia frente a los dos anteriores es el back-end: el modelo oficial y la variante "uncensored" apuntan a GPU, mientras que este repositorio está optimizado para Tenstorrent. No se dispone de datos de rendimiento comparativo entre las tres variantes.

## Limitaciones y advertencias
- Es una variante "uncensored": los mecanismos de rechazo del modelo oficial están reducidos o eliminados, lo que implica mayor riesgo de generar contenido dañino, ilegal o sesgado y traslada la responsabilidad de filtrado al operador.
- Riesgo de alucinación no medido: no hay benchmarks publicados ni evaluación de calidad tras la cuantización BFP4, por lo que se desconoce la degradación respecto al modelo en BF16.
- La cuantización de 4 bits suele degradar tareas sensibles a precisión numérica (matemáticas, código, instrucciones largas); no hay datos que confirmen o descarten el impacto.
- El modelo es de acceso restringido (gated): requiere aceptar condiciones en Hugging Face antes de la descarga y el uso.
- Licencia Apache-2.0 sobre el artefacto: conviene revisar la licencia del modelo base Qwen y las condiciones de uso del modelo intermedio "uncensored", que pueden imponer restricciones adicionales no reflejadas en el campo de la etiqueta.
- Idiomas soportados no declarados: no se garantiza cobertura multilingüe fuera del inglés y chino habituales en la familia Qwen.
- Dependencia de la pila `tt-metal`/`ttnn`: el formato BFP4 es específico de Tensix, por lo que no es portable a otros aceleradores sin reconversión.
- No se documenta longitud de contexto; no debe asumirse la ventana del modelo base sin verificación.
- Artefacto muy reciente (creado en noviembre de 2026) y con 0 likes: no hay evidencia comunitaria de estabilidad ni de correcciones.

## Enlaces
- Hugging Face: https://huggingface.co/Xylolabs/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive-Tenstorrent-Tensix-BFP4
- Modelo base (variante uncensored): https://huggingface.co/HauhauCS/Qwen3.6-35B-A3B-Uncensored-HauhauCS-Aggressive
- Modelo original: https://huggingface.co/Qwen/Qwen3.6-35B-A3B
- Repositorio Tenstorrent tt-metal (referenciado en las etiquetas): no se incluye URL en la información disponible
- Papers, blogs y demos adicionales: no disponibles en la información proporcionada
