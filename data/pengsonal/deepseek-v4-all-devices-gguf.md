# pengsonal/DeepSeek-V4-All-Devices-GGUF

## Resumen

DeepSeek-V4-All-Devices-GGUF es un repositorio de cuantizaciones GGUF mantenido por el usuario `pengsonal` que agrupa, en un solo lugar y ordenados por requisitos de hardware, los destilados "uncensored" de 4B y 9B derivados de DeepSeek V4 y V4.1, ademas de enlazar las versiones oficiales de otros autores. No es un modelo entrenado desde cero: distribuye archivos GGUF listos para `llama.cpp` de los destilados creados por Jackrong (sobre Qwen3.5) y modificados con la tecnica Heretic por `xtools-at` para reducir los rechazos.

El interes practico del repositorio es su funcion de indice: cubre desde telefonos con 4-6 GB de RAM (4B en Q3_K_M, 2,32 GB) hasta estaciones de trabajo (9B en Q6_K), e incluye proyectores de vision `mmproj` para entrada de imagen. Los pesos completos de DeepSeek V4-Flash (MoE de 284B, 13B activos) y V4.1-Flash (552B de backbone mas 196B de parametros Engram) no se alojan aqui, solo se enlazan.

Es relevante porque permite ejecutar variantes ligeras de la familia V4 en hardware de consumo y movil, algo imposible con los modelos completos, aunque conviene tener claro que los destilados 4B/9B son modelos Qwen3.5 pequenos y no el DeepSeek V4 original.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (destilados Qwen3.5 de 4B y 9B); los modelos completos son MoE (V4-Flash: 284B, 13B activos; V4.1-Flash: 552B backbone + 196B Engram) |
| Parametros totales | 4.326.350.848 (metadatos del Hub, variante 4B); 9B para la variante 9B |
| Parametros activos | no disponible para los destilados; 13B activos en V4-Flash (solo enlazado) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | Q3_K_M, Q4_K_M, Q6_K (los dos primeros confirmados en el repositorio); proyectores mmproj en Q8_0 |
| Idiomas soportados | no disponible |
| Licencia | mixed-mit-apache-2.0 (declarada en la model card como `license: other`) |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

Los modelos 4B y 9B son destilados de Qwen3.5 entrenados por Jackrong sobre salidas de DeepSeek V4. La version "Uncensored Distill" es la misma base Qwen3.5 a la que `xtools-at` aplico la herramienta Heretic para reducir los rechazos (el autor describe una modificacion de ese tipo en las etiquetas del repositorio). El repositorio `pengsonal` aporta exclusivamente las cuantizaciones GGUF de esas variantes, no informacion de entrenamiento, tokens vistos ni composicion del dataset, datos que no estan disponibles.

Los modelos completos de la familia, presentes solo como enlaces, siguen arquitecturas MoE (Mezcla de Expertos): V4-Flash con 284B parametros y 13B activos, y V4.1-Flash con 552B de backbone mas 196B parametros Engram, un componente adicional de la arquitectura. No se detalla en la informacion disponible si hubo RLHF, DPO ni estrategias de decodificacion especulativa en los destilados.

## Capacidades

- Generacion de texto conversacional en ingles y probablemente otros idiomas (los idiomas no estan declarados, por lo que el rendimiento multilingue no se puede confirmar).
- Razonamiento y codigo, heredados de la capacidad de los destilados de Qwen3.5 sobre DeepSeek V4.
- Entrada de imagen mediante proyectores de vision `mmproj` (Q8_0, 0,37 GB para 4B y 0,62 GB para 9B) que se cargan junto al modelo en `llama.cpp`.
- Modo "uncensored": rechazos reducidos mediante abliteracion/Heretic, lo que cambia el comportamiento ante solicitudes sensibles pero no elimina la posibilidad de generar contenido inadecuado.
- Ejecucion local en dispositivos de consumo, telefonos y equipos sin GPU mediante `llama.cpp` y formatos GGUF.
- Compatible con endpoints (etiqueta `endpoints_compatible` del Hub), lo que permite desplegarlo tras APIs compatibles con Hugging Face.
- Soporte de tool calling, function calling y agentes: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente conversational en movil: el 4B en Q3_K_M ocupa 2,32 GB y cabe en telefonos de 4-6 GB de RAM; permite tener un modelo local sin red ni privacidad comprometida.
- Portatiles antiguos con 8 GB o mas: el 4B en Q4_K_M (2,78 GB) ofrece mejor calidad con consumo reducido.
- Equipos de sobremesa sin GPU con 16 GB de RAM: el 9B en Q4_K_M (5,78 GB) se ejecuta solo en CPU, adecuado para prototipos y tareas de texto.
- Procesamiento de imagenes en local: combinando el 9B con el proyector mmproj Q8_0 (0,62 GB) se puede analizar capturas o documentos escaneados sin subirlos a la nube.
- Evaluacion de modelos "sin censura" para investigacion: permite estudiar el efecto de la abliteracion sobre tasas de rechazo y coherencia en un tamano manejable (4B/9B) frente a los pesos completos.
- Generacion de contenido creativo sin filtros estrictos: los destilados uncensored sirven para tareas donde los modelos con alineamiento estandar rechazan solicitudes, con las advertencias legales y de seguridad correspondientes.
- Integracion en pipelines CI/CD o scripts de automatizacion de texto con endpoints compatibles: el repo indica compatibilidad con endpoints, aunque no documenta tool calling.
- Despliegue en multiples SW: permite usar `llama.cpp`, `ollama` (importando el GGUF) y otros frameworks que consumen formatos GGUF unificados.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio no incluye tablas de MMLU, HumanEval, GSM8K ni comparativas numericas con los modelos oficiales o destilados.

## Requisitos de hardware

- 4B Q3_K_M: 2,32 GB de archivo, requiere 3,3-4,3 GB de RAM; cabe en telefonos de 4-6 GB.
- 4B Q4_K_M: 2,78 GB de archivo, requiere 3,8-4,8 GB de RAM; telefonos de 8 GB o portatiles antiguos.
- 9B Q3_K_M: 4,74 GB de archivo, requiere 5,7-6,7 GB de RAM; PC con 8 GB sin GPU (ajustado).
- 9B Q4_K_M: 5,78 GB de archivo, requiere 6,8-7,8 GB de RAM; PC con 16 GB sin GPU.
- 9B Q6_K: recomendado por el autor para GPUs de 12 GB.
- Proyectores de vision: 0,37 GB (4B) y 0,62 GB (9B) adicionales sobre el modelo.
- GPU: no se indican modelos especificos como A100, H100 o RTX 4090; solo la recomendacion de 12 GB de VRAM para el 9B en Q6_K.
- Despliegue: `llama.cpp` (libreria declarada), `ollama` medianamente compatible por el formato GGUF, y plataformas que acepten GGUF. No se menciona vLLM ni TGI.
- Latencia y throughput: no disponibles.
- Los modelos completos (V4-Flash, V4.1-Flash) no caben en consumo; necesitan workstation, servidor o varios GPU.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek-V4-Pro Qwen3.5 4B (mradermacher GGUF) | 4,3B | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| DeepSeek-V4-Pro Qwen3.5 9B (mradermacher GGUF) | 9B | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| DeepSeek-V4.1-Flash-1017 Distill Qwen 9B (Jackrong) | 9B | no disponible | no disponible | no disponible | GGUF en Hugging Face |
| DeepSeek-V4-Flash (completo) | 284B (13B activos) | no disponible | no disponible | no disponible | solo enlazado |
| DeepSeek-V4.1-Flash (completo) | 552B backbone + 196B Engram | no disponible | no disponible | no disponible | solo enlazado |

La diferencia clave entre las filas es que las dos primeras y la tercera son destilados sobre Qwen3.5 con cuantizacion GGUF, mientras que los modelos completos son MoE de gran tamano no aptos para consumo. Los datos de rendimiento y licencias de los modelos base no estan disponibles en la informacion proporcionada.

## Limitaciones y advertencias

- Sesgos conocidos: no disponibles; al ser destilados de Qwen3.5 y modificados con Heretic, no hay documentacion sobre sesgos.
- Riesgo de alucinacion: propio de modelos de 4B y 9B; al ser destilados sobre salidas de un modelo mayor, pueden imitar su estilo sin la misma capacidad de razonamiento.
- Contexto e idioma: la longitud de contexto y los idiomas no estan declarados, por lo que su uso multilingue o de contexto largo no se puede garantizar.
- Licencia: declarada como `mixed-mit-apache-2.0` y `other` en la model card; al ser un repositorio derivado con multiples modelos base y autores, conviene revisar la licencia de cada modelo base (mradermacher, xtools-at, Jackrong) antes de uso comercial. La licencia exacta y las condiciones no estan detalladas en la informacion proporcionada.
- Contenido: los modelos "uncensored" reducen rechazos, lo que aumenta el riesgo de generar contenido danino, ilegal o sensible; son adecuados para investigacion, no para produccion sin moderacion.
- Los destilados no equivalen al DeepSeek V4 original; el autor lo advierte explicitamente.
- Los modelos completos V4-Flash y V4.1-Flash no estan alojados aqui y requieren hardware de servidor.
- Repositorio con 0 descargas y 0 likes en el momento de la consulta, lo que no permite validar la calidad de las cuantizaciones de forma comunitaria.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/pengsonal/DeepSeek-V4-All-Devices-GGUF
- Modelo base 4B (xtools-at): https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic
- Modelo base 9B (xtools-at): https://huggingface.co/xtools-at/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic
- GGUF 4B (mradermacher): https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-UNCENSORED-heretic-GGUF
- GGUF 9B (mradermacher): https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-UNCENSORED-heretic-GGUF
- GGUF 4B oficial: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-4B-GGUF
- GGUF 9B oficial: https://huggingface.co/mradermacher/DeepSeek-V4-Pro-Qwen3.5-9B-GGUF
- Distill 9B V4.1-Flash (Jackrong): https://huggingface.co/Jackrong/DeepSeek-V4.1-Flash-1017-Distill-Qwen-9B-GGUF
- Licencia detallada: https://huggingface.co/pengsonal/DeepSeek-V4-All-Devices-GGUF#license
