# synthetic-minds/Inkling-2-Mini-Astral-GGUF

## Resumen

Inkling-2-Mini Astral GGUF es una cuantización comunitaria del modelo base `thinkingmachines/Inkling-2-Mini`, publicada por el usuario `synthetic-minds` y generada con el cuantizador Prism Dynamic 2.0 de PrismMLX. El modelo original, de Thinking Machines Lab (20 de noviembre de 2026), es un transformer autorregresivo con arquitectura de bucle ("looped transformer") y capas feed-forward de mezcla de expertos dispersa (MoE). Esta variante redistribuye los pesos en formato GGUF para su ejecución en llama.cpp, con especial atención a Apple silicon y al backend Metal.

El interés de esta ficha radica en que combina un diseño poco habitual —12 de sus 24 capas de decodificador comparten pesos y se ejecutan tres veces, lo que da 48 aplicaciones de capa por token— con un total de 26.400 millones de parámetros y solo 3.400 millones activos (aproximadamente 5.400 millones efectivos contando el bucle). El repositorio ofrece siete recetas de cuantización, desde Q4_K_M (17,38 GiB) hasta Q8_0 (25,91 GiB), e incluye mediciones de calidad (divergencia KL, acuerdo top-1 y perplejidad) frente a la referencia Q8_0.

Es relevante ahora porque permite ejecutar localmente un MoE de 26B con ruta activa pequeña en equipos con memoria unificada, algo que hasta hace poco exigía infraestructura de servidor. Conviene señalar que estos GGUF son solo texto: el modelo base es multimodal, pero el repositorio no incluye el proyector de visión.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | `inkling2_loop`, transformer multimodal con bucle y MoE disperso; 24 capas de decodificador, las 12 centrales aplicadas 3 veces (48 aplicaciones por token) |
| Parametros totales | 26,4B (26.070.385.152 segun metadatos del Hub) |
| Parametros activos | 3,4B activos; ~5,4B efectivos con el bucle |
| Longitud de contexto | 1.048.576 tokens configurados; ventana deslizante de 1.024 tokens en la atencion local |
| Tipos de cuantizacion | Q4_K_M, Q5_K_S, Q5_K_M, Q6_K_S, Q6_K, Q6_K_L, Q8_0 (Prism Dynamic 2.0, precision mixta por tensor) |
| Idiomas soportados | Ingles y multilingue (segun etiquetas del Hub) |
| Licencia | Apache 2.0 |
| Formato de pesos | GGUF (llama.cpp); el repo ocupa 161,0 GB en total |

Datos adicionales de arquitectura: tamano oculto 2.304, 128 expertos enrutados por capa con top-8 por token, anchura feed-forward del experto 1.152, vocabulario del tokenizador de 201.024 tokens y atencion hibrida local/global.

## Arquitectura y entrenamiento

El backbone linguistico es un transformer autorregresivo con capas de mezcla de expertos dispersa y un mecanismo de bucle: el checkpoint define 24 capas de decodificador, de las cuales las 12 centrales comparten pesos y se ejecutan tres veces, sumando 48 aplicaciones de capa por token generado. Cada capa enruta cada token a 8 de sus 128 expertos. El diseño incrementa el computo por token sin aumentar proporcionalmente el numero de matrices de pesos activas, de forma distinta a un modelo denso convencional. La atencion es hibrida local/global, con ventana deslizante de 1.024 tokens.

La cuantizacion de este repositorio es Prism Dynamic 2.0, producida por PrismMLX, y emplea layouts de precision mixta por tensor: mantiene las matrices de atencion y de salida en Q8_0 mientras reduce las proyecciones de expertos enrutados, que concentran el almacenamiento. Se uso imatrix. La model card no detalla el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO; esos datos figuran como no disponibles. El modelo base incluye un vision transformer para entrada de imagen, pero los GGUF de este repositorio contienen unicamente el decodificador de lenguaje, sin tensores de vision ni proyector independiente.

## Capacidades

- Generacion de texto conversacional en ingles y multilingue, con etiqueta de pipeline `text-generation`.
- Razonamiento y generacion de codigo: no hay evaluaciones especificas publicadas en la informacion disponible, pero el modelo esta etiquetado como conversacional y de proposito general.
- Contexto largo: configuracion de hasta 1.048.576 tokens, con atencion local de ventana deslizante de 1.024 tokens combinada con atencion global.
- Capacidad multimodal en el modelo base (entrada de imagen via vision transformer), no disponible en estos GGUF de solo texto.
- Soporte de tool calling y function calling: no disponible en la informacion proporcionada.
- Soporte de agentes y razonamiento multi-paso: no disponible en la informacion proporcionada.
- Capacidades especiales (modo de pensamiento, audio): no disponible en la informacion proporcionada; las etiquetas del Hub no mencionan modo think ni audio.

## Casos de uso

- Asistente conversacional local en Mac: con Q4_K_M (17,38 GiB) o Q5_K_S (17,85 GiB) el modelo cabe en equipos Apple silicon con 32 GB de memoria unificada, ejecutandose sobre Metal via llama.cpp con la ruta activa de 3,4B parametros.
- Procesamiento de documentos extensos: la configuracion admite hasta 1M de tokens, adecuada para resumir o consultar contratos, informes o bases de codigo largas, siempre que se ajuste `-c` y se presupueste la memoria del KV cache.
- Generacion de codigo en local para entornos con requisitos de privacidad: al ser pesos Apache 2.0 y ejecutarse sin red, encaja en estaciones de trabajo donde el codigo no puede salir a la nube.
- Chat multi-turno con contexto persistente: la combinacion de atencion global y ventana deslizante de 1.024 tokens permite mantener coherencia en conversaciones largas sin recalcular todo el historial.
- Prototipado de agentes y evaluacion de arquitecturas MoE en bucle: util para investigadores que quieran medir el comportamiento de un transformer con capas reutilizadas tres veces frente a un denso de tamano equivalente.
- Despliegue en servidores con llama.cpp como backend compatible con endpoints: la etiqueta `endpoints_compatible` indica que puede exponerse tras una API compatible con OpenAI para integrarse en pipelines existentes.
- Inferencia en portatiles de gama alta con 24-32 GB de RAM unificada: las variantes Q4 y Q5 son el punto de entrada realista para uso personal o de desarrollo.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona mediciones de calidad de la cuantizacion (divergencia KL, acuerdo top-1 y perplejidad frente a Q8_0), pero no se incluyen las cifras en el material proporcionado.

## Requisitos de hardware

- VRAM/memoria unificada para inferencia: el peso en disco va de 17,38 GiB (Q4_K_M) a 25,91 GiB (Q8_0). Hay que sumar buffers de Metal y runtime, KV cache (que crece con el contexto), sobrecarga de macOS y otras aplicaciones.
- GPU recomendadas: el repositorio esta orientado a Apple silicon con Metal; para servidores x86 no se indican GPU concretas (no disponible).
- Cabe en GPU consumer: si, en equipos Apple silicon con 32 GB o mas de memoria unificada usando Q4_K_M o Q5_K_S; con 24 GB conviene Q4_K_M y contextos moderados.
- Opciones de despliegue: llama.cpp (build reciente con soporte de Metal e Inkling-2), con etiqueta `endpoints_compatible`; no se mencionan vLLM, TGI ni Ollama en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se han proporcionado datos de modelos comparables en la informacion disponible. Como referencia estructural, el propio modelo base `thinkingmachines/Inkling-2-Mini` es la alternativa directa en precision completa o en otros formatos, y las distintas recetas GGUF del mismo repositorio (Q4_K_M, Q5_K_S, Q5_K_M, Q6_K_S, Q6_K, Q6_K_L, Q8_0) permiten intercambiar tamano por fidelidad. No se dispone de comparaciones con otros MoE de tamano similar.

## Limitaciones y advertencias

- Es una cuantizacion comunitaria de Tudor Iustin / PrismMLX, no una publicacion oficial de Thinking Machines; el repositorio no incluye llama.cpp.
- Solo texto: los GGUF no contienen el proyector de vision del modelo base, por lo que no hay capacidad de imagen.
- El limite de 1M de tokens es de configuracion; en la practica el KV cache crece con el contexto y consume memoria adicional al archivo de pesos.
- La cuantizacion introduce degradacion frente a Q8_0; la model card reporta mediciones de KL, top-1 y perplejidad, pero no se han facilitado las cifras.
- Riesgo de alucinacion y sesgos conocidos: no disponible en la informacion proporcionada.
- Idiomas: etiquetado como ingles y multilingue, sin lista cerrada de idiomas ni evaluaciones por idioma.
- Licencia Apache 2.0, permisiva para uso comercial, heredada del modelo base; conviene verificar los terminos del modelo original y del cuantizador.
- Requiere una build reciente de llama.cpp con soporte de Inkling-2 y Metal; versiones antiguas no cargaran la arquitectura `inkling2_loop`.

## Enlaces

- Repositorio GGUF: https://huggingface.co/synthetic-minds/Inkling-2-Mini-Astral-GGUF
- Modelo base: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Perfil del cuantizador: https://huggingface.co/tudor-iustin22
- PrismMLX: https://github.com/tudor-22/PrismMLX
- llama.cpp: https://github.com/ggml-org/llama.cpp
- ggml: https://github.com/ggml-org/ggml
- Licencia Apache 2.0: https://www.apache.org/licenses/LICENSE-2.0
