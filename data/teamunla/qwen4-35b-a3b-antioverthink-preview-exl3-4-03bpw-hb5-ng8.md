# TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-4.03bpw-hb5-ng8

## Resumen

Qwen4-35B-A3B-AntiOverthink-Preview es un ajuste fino de la familia Qwen4 de arquitectura MoE (mezcla de expertos) realizado por TeamUNLa (Comunidad de Sistemas de la UNLa). El modelo parte de una variante adaptada para codigo (harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview) y aplica un ajuste orientado a reducir el exceso de razonamiento (overthinking), es decir, evitar que el modelo extienda innecesariamente sus bloques de pensamiento con etiquetas think. Cuenta con 35B parametros totales, unos 3B activos por token, una cache de embeddings n-gram de 20B parametros y 2B adicionales en cabezas MTP.

La ficha corresponde a la conversion a formato ExLlamaV3 (EXL3) cuantizada a 4.03 bpw con asignacion no uniforme de bits por tensor (esquema hb5-ng8), preparada para ejecucion en PC domesticos. Es una version preliminar (preview) centrada en reducir el overthinking; el autor anuncia una v1.0 con mejoras en el ajuste, plantilla de chat, cabezas MTP y un modelo borrador DFlash dedicado.

Es relevante ahora porque demuestra el ecosistema de cuantizacion local sobre modelos MoE con embeddings n-gram de gran tamano (20B parametros) que pueden transmitirse desde SSD en tiempo de ejecucion, permitiendo ejecutar un modelo de 35B en GPU de consumo con 8 GB de VRAM y 36 GB de memoria total. La licencia es Apache 2.0 y los idiomas declarados son espanol e ingles.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | MoE (mezcla de expertos) tipo Qwen4, con cache de embeddings n-gram y cabezas MTP |
| Parametros totales | 35B (mas 20B de embeddings n-gram y 2B de MTP segun la model card); metadatos del Hub: 10.052.034.176 pesos completos |
| Parametros activos | ~3B por token |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | ExLlamaV3 (EXL3) 4.03 bpw con hb5-ng8 (asignacion no uniforme de bits por tensor) |
| Idiomas soportados | espanol (es), ingles (en) |
| Licencia | apache-2.0 |
| Formato de pesos | safetensors en formato EXL3 (ExLlamaV3); tamano de descarga 40,9 GB; tamano del repo 41,0 GB |

## Arquitectura y entrenamiento

El modelo es una arquitectura MoE de la familia Qwen4 con 35B parametros totales y aproximadamente 3B activos por token. Incorpora dos componentes poco habituales: una cache de embeddings n-gram de 20B parametros, que puede leerse desde disco en tiempo de ejecucion siempre que resida en un SSD (los discos mecanicos no tienen latencia suficiente para busquedas aleatorias en tiempo real), y 2B parametros en cabezas MTP (multi-token prediction). El modelo base BF16 es TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16, que a su vez parte del trabajo harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview.

El ajuste AntiOverthink reduce la tendencia del modelo base a extender innecesariamente los bloques de pensamiento (etiquetas think), de modo que el modelo dedica menos computo a razonamiento circular y entrega resultados iguales o mejores en menos tiempo. No se detallan en la informacion disponible los datos de entrenamiento (numero de tokens, composicion del dataset) ni si se emplearon RLHF o DPO. La cuantizacion EXL3 a 4.03 bpw emplea una asignacion no uniforme de bits por tensor para preservar la capacidad de razonamiento con un tamano reducido.

## Capacidades

- Generacion de texto conversacional y modo de razonamiento con etiquetas think, con la tendencia a extender el bloque de pensamiento reducida respecto al modelo base.
- Generacion de codigo y trabajo en modo agente (el modelo base esta adaptado a partir de una variante orientada a codigo, opencode).
- Compatibilidad con la API de OpenAI mediante TabbyAPI, lo que permite integrarlo como agente en VS Code y otros IDEs.
- Soporte multilingue limitado a espanol e ingles.
- Prediccion multi-token (MTP) integrada, con 2B parametros dedicados.
- No se documenta el soporte de tool calling o function calling en la informacion disponible.

## Casos de uso

- Asistente de codigo en IDE: se ejecuta bajo TabbyAPI con API compatible con OpenAI y se conecta como agente en VS Code; el ajuste AntiOverthink reduce la latencia percibida al evitar bloques de pensamiento largos.
- Desarrollo local en PC domestico: gracias a la cuantizacion de 4.03 bpw y al offloading de capas/expertos entre VRAM y RAM, se puede ejecutar un modelo MoE de 35B con 8 GB de VRAM y 36 GB totales.
- Servidor de chat en espanol e ingles: el modelo declara soporte para ambos idiomas y puede servir conversaciones multilingues en local sin depender de servicios en la nube.
- Prototipado de agentes de codigo: el modelo base proviene de una adaptacion para opencode, por lo que es adecuado para flujos de edicion y generacion de codigo con tool calling si la plantilla lo permite.
- Laboratorio educativo o de investigacion: el modelo pertenece a la Comunidad de Sistemas de la UNLa y sirve como ejemplo reproducible de cuantizacion EXL3, ajuste AntiOverthink y despliegue local de MoE.
- Evaluacion comparativa de tecnicas de reduccion de overthinking: para investigadores que comparan el tiempo de razonamiento y la calidad de respuesta entre el base BF16 y la variante ajustada.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM minima recomendada: 8 GB, repartiendo capas y expertos entre VRAM y RAM.
- Memoria total recomendada (VRAM + RAM): aproximadamente 36 GB.
- GPU recomendadas: para CUDA, cualquier GeForce GTX 10 o posterior con VRAM suficiente; para ROCm, Radeon RX 7000 o superior (RX 6800 y superiores de la serie 6000 deberian funcionar, aunque no fueron probadas). Las GPU Intel no estan soportadas.
- Almacenamiento: SSD obligatorio para la cache de embeddings n-gram de 20B parametros; los discos mecanicos no cumplen la latencia necesaria.
- Opciones de despliegue: ExLlamaV3 y TabbyAPI (servidor compatible con API OpenAI). No se documenta soporte para llama.cpp, Ollama, vLLM ni TGI.
- Latencia y throughput: no disponibles; la model card afirma que la combinacion AntiOverthink y cuantizacion produce una velocidad notablemente mayor, pero sin cifras.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-AntiOverthink-Preview (EXL3 4.03 bpw) | 35B totales, ~3B activos, 20B embeddings n-gram, 2B MTP | no disponible | apache-2.0 | Hugging Face, libreria exllamav3 |
| TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16 | mismo base en BF16 | no disponible | apache-2.0 (segun metadatos) | Hugging Face |
| harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview | MoE 35B (adaptacion opencode) | no disponible | no disponible | Hugging Face |

No se dispone de datos de rendimiento comparativo entre estas variantes en la informacion proporcionada.

## Limitaciones y advertencias

- Version preliminar (preview): el autor advierte que la v1.0 con mejoras de ajuste, plantilla de chat, cabezas MTP y modelo borrador DFlash se publicara en unas semanas.
- Dependencia de SSD: la cache de embeddings n-gram de 20B parametros debe residir en SSD; ejecutarla desde HDD produce latencias inaceptables.
- Requisitos de memoria altos: 36 GB de VRAM + RAM en total; en consumer GPU de 8 GB solo funciona con offloading y rendimiento degradado.
- Soporte limitado de hardware: TabbyAPI solo soporta CUDA y ROCm; Intel no esta soportado.
- Sesgos y alucinacion: no hay informacion disponible sobre sesgos conocidos ni tasas de alucinacion.
- Idiomas: solo espanol e ingles; no se documenta soporte para otros idiomas.
- Plantilla de chat: el autor indica que la plantilla de chat se mejorara en la version final, por lo que puede haber incongruencias en esta preview.
- Licencia Apache 2.0 permite uso comercial, pero al proceder de un modelo base de terceros (Qwen4) y de un adaptacion de harness-hub, conviene revisar las condiciones de esos modelos.
- Metadatos del Hub: los 10.052.034.176 parametros registrados no coinciden con los 35B + 20B + 2B indicados en la model card; la diferencia puede deberse a pesos no almacenados o a componentes segregados.

## Enlaces

- Hugging Face (variante EXL3): https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-exl3-4.03bpw-hb5-ng8
- Modelo base BF16: https://huggingface.co/TeamUNLa/Qwen4-35B-A3B-AntiOverthink-Preview-BF16
- Modelo base adaptado (harness-hub): https://huggingface.co/harness-hub/Qwen4-35B-A3B-opencode-adapted-xhigh-preview
- Indice de modelos LLMs-UNLa: https://huggingface.co/TeamUNLa/LLMs-UNLa
- ExLlamaV3: https://github.com/turboderp-org/exllamav3
- TabbyAPI: https://github.com/theroyallab/tabbyAPI
