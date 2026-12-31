# npario/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-i1-GGUF

## Resumen

Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-i1-GGUF es una recopilación de cuantizaciones GGUF (con calibración imatrix) del modelo de 27.854.794.240 parámetros `Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster`, publicado por el usuario `npario` en Hugging Face y generado con la herramienta de cuantización de mradermacher (formato `i1`, tensor de salida cuantizado, conversión tipo Hugging Face).

El modelo base está afinado específicamente para rol en vivo, escritura creativa y narración de partidas de rol de mesa (TTRPG), con etiquetas explícitas de `roleplay`, `storywriting`, `sillytavern`, `open-game-master`, `dnd`, `tool-calling`, `function-calling`, `dpo`, `deslopped` y `uncensored`: es decir, un modelo sin censura alineado mediante DPO y limpiado de artefactos de alineamiento, pensado para ser usado como Game Master automatizado y como motor de personajes en frontends tipo SillyTavern.

Su relevancia práctica es que permite ejecutar un modelo de ~27,85 mil millones de parámetros en hardware de consumo o en servidores modestos gracias a las cuantizaciones GGUF de 6,6 GB (IQ1_S) hasta ~30 GB y más, manteniendo el soporte de llamadas a herramientas necesario para gestionar dados, inventario, fichas de personaje y estado de la partida. Los idiomas declarados se limitan al inglés.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (no se detalla en la información disponible); etiquetado como modelo de visión en la model card del cuantizador |
| Parametros totales | 27.854.794.240 (~27,85 mil millones) |
| Parametros activos | no disponible (no se indica que sea MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | GGUF i1 (imatrix): IQ1_S, IQ1_M, IQ2_XXS, IQ2_XS, IQ2_S, IQ2_M, Q2_K_S, Q2_K, IQ3_XXS, IQ3_XS, Q3_K_S, IQ3_S, IQ3_M, Q3_K_M, Q3_K_L, además de IQ4_XS, Q4_K_S, Q4_K_M, Q4_0, Q4_1, Q5_K_S, Q5_K_M, Q6_K, IQ4_NL y fichero imatrix |
| Idiomas soportados | en (inglés) |
| Licencia | apache-2.0 |
| Formato de pesos | GGUF (cuantizaciones del modelo base en safetensors no incluidas en este repo) |

## Arquitectura y entrenamiento

No se proporciona en la información disponible una descripción técnica de la arquitectura del modelo base: no se detalla número de capas, tipo de atención, dimensiones ocultas ni si emplea atención lineal, decodificación especulativa u otras innovaciones. Los metadatos del Hub indican 27.854.794.240 parámetros y la model card del cuantizador menciona que el modelo base admite entrada de visión (los ficheros `mmproj`, si existen, se distribuyen en el repositorio estático de mradermacher).

Sobre el entrenamiento del modelo base solo se conocen las etiquetas declaradas: ajuste mediante DPO (`dpo`), proceso de `deslopped` (eliminación de artefactos de alineamiento) y `uncensored` (sin filtros de rechazo). El repositorio actual no contiene el entrenamiento original, sino las cuantizaciones generadas a partir de él con `quantize_version: 2`, `output_tensor_quantised: 1`, `convert_type: hf` y calibración mediante fichero imatrix de 0,1 GB. No se especifican número de tokens de entrenamiento, composición del dataset ni receta de RLHF.

## Capacidades

- Generación de texto creativo en inglés: ficción, narrativa interactiva y descripciones de escena.
- Roleplay multi-personaje y mantenimiento de personas consistentes, orientado a SillyTavern y frontends equivalentes.
- Narración de partidas de rol de mesa (D&D y otros TTRPG) como Game Master: descripción de escenarios, resolución narrativa y control de NPC.
- Soporte de tool calling y function calling para integrar acciones estructuradas (tiradas de dados, actualización de inventario, consulta de fichas).
- Razonamiento multi-paso orientado a agentes, según las etiquetas `tool-calling`, `function-calling` y `open-game-master`.
- Modo conversacional (`conversational`) compatible con endpoints de inferencia estándar.
- Capacidad multimodal de visión heredada del modelo base (los ficheros `mmproj`, si existen, están en el repositorio estático).
- Modelo sin censura: no aplica rechazos por contenido sensible, según la etiqueta `uncensored`.
- Multilingüe: limitado al inglés según el campo `language`.

## Casos de uso

- Game Master automatizado en partidas de TTRPG: el modelo actúa como narrador y árbitro, usando tool calling para resolver tiradas de dados y actualizar el estado de la partida; el ajuste específico (`open-game-master`, `dnd`, `ttrpg`) lo hace adecuado para este escenario sin ingeniería de prompts extensa.
- Personajes de rol en SillyTavern: integrado en el frontend mediante el endpoint compatible con la API de OpenAI, mantiene conversaciones multi-turno con personas definidas en las fichas de personaje; la etiqueta `sillytavern` indica compatibilidad y ajuste previo para ese formato de prompt.
- Escritura creativa asistida: generación de capítulos, diálogos y descripciones de escena en inglés con menor tasa de rechazos, útil para autores que necesitan borradores sobre temas sensibles sin bloqueos del modelo.
- Simulación de NPC en videojuegos narrativos: el modelo puede gestionar diálogos ramificados y reacciones de personajes no jugadores mediante function calling para consultar el estado del mundo.
- Prototipado de agentes con herramientas: las etiquetas `tool-calling` y `function-calling` permiten usarlo como base para agentes que ejecutan acciones estructuradas en dominios narrativos o de simulación.
- Despliegue en hardware de consumo: las cuantizaciones IQ3_M (12,9 GB) o Q4_K_M permiten ejecutar el modelo localmente en GPUs de 16-24 GB con llama.cpp, Ollama o LM Studio para uso personal en escritura y rol.
- Evaluación de cuantizaciones: el fichero imatrix de 0,1 GB y el rango completo de cuantizaciones (de IQ1_S a Q6_K) permiten comparar calidad frente a tamaño para elegir el punto de equilibrio en un despliegue concreto.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia (según tamaño del fichero GGUF más overhead de contexto y KV cache):
  - IQ1_S: 6,6 GB de pesos, apto para GPUs de 8 GB con contexto corto.
  - IQ2_M / Q2_K: 9,9-10,8 GB, apto para GPUs de 12 GB.
  - IQ3_M / Q3_K_L: 12,9-14,8 GB, apto para GPUs de 16-24 GB.
  - Q4_K_M / Q5_K_M / Q6_K: aproximadamente 17-30 GB según el fichero, requiere GPUs de 24 GB o superiores.
- GPU recomendadas: RTX 4090 (24 GB) para cuantizaciones IQ4/IQ5 con contexto moderado; A100 40/80 GB, H100 o L40S para cuantizaciones altas (Q5/Q6) y contextos largos; RTX 3060 12 GB o RTX 4070 para cuantizaciones IQ2/IQ3.
- Cabe en GPU de consumo: sí, en el rango IQ1_S a IQ3_M en tarjetas de 8-24 GB; las cuantizaciones Q5/Q6 requieren 24 GB o más.
- Opciones de despliegue: llama.cpp y derivados (Ollama, LM Studio, koboldcpp, text-generation-webui); los endpoints compatibles con la API de OpenAI permiten usarlo con SillyTavern y otros frontends. vLLM y TGI no soportan GGUF de forma nativa, por lo que requerirían el modelo base en safetensors.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base ni de modelos comparables en la información proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, este modelo se sitúa en la categoría de ~27-30B parámetros cuantizados en GGUF, compitiendo por categoría con otros modelos de rol sin censura del mismo rango de tamaño, pero no se dispone de sus especificaciones en esta búsqueda.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-i1-GGUF | 27,85B | no disponible | apache-2.0 | GGUF en Hugging Face |
| Alternativas de ~30B para rol sin censura | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Sesgos conocidos: no se documentan en la información disponible; el ajuste `uncensored` y `deslopped` reduce los rechazos y puede producir contenido sensible sin advertencias, lo que exige moderación externa en producción.
- Riesgo de alucinación: no se han publicado evaluaciones de fidelidad; en tareas de rol y narrativa el modelo puede inventar reglas, estados o hechos de la partida si no se le proporcionan mediante herramientas o contexto.
- Limitaciones de contexto e idioma: solo se declara inglés (`en`); la longitud de contexto no está especificada, lo que obliga a verificar el valor real en la configuración antes de desplegar conversaciones largas.
- Restricciones de licencia: licencia apache-2.0, que permite uso comercial con atribución y sin garantías; el modelo base pertenece a `Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster` y se recomienda revisar su licencia original por si impone condiciones adicionales.
- Cuantizaciones de baja precisión: los ficheros IQ1_S (6,6 GB) e IQ2_XXS (8,1 GB) degradan notablemente la calidad; la propia model card advierte de su uso "for the desperate" y de calidad "very low".
- Modelo de visión: si se necesita la capacidad multimodal, los ficheros `mmproj` no están en este repositorio sino en el repositorio estático de mradermacher; sin ellos, la entrada de imágenes no funciona.
- Modelo recién publicado: 0 descargas y 0 likes en el momento de la consulta, sin validación comunitaria ni benchmarks publicados.
- Riesgo de contenido inapropiado en entornos no controlados: combinado con el ajuste sin censura, no es adecuado para aplicaciones orientadas a menores o usuarios generales sin filtros adicionales.

## Enlaces

- Repositorio GGUF: https://huggingface.co/npario/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-i1-GGUF
- Modelo base: https://huggingface.co/Provider/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster
- Repositorio estático de cuantizaciones (mradermacher): https://huggingface.co/mradermacher/Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-GGUF
- Página de resumen del cuantizador: https://hf.tst.eu/model#Muse-Glimmer-1.5-30B-Uncensored-Epigon-Delphinus-Beta-RPG-GameMaster-i1-GGUF
- Guía de uso de GGUF (TheBloke): https://huggingface.co/TheBloke/KafkaLM-70B-German-V0.1-GGUF
