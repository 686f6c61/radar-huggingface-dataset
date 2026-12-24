# OpenSilly/Silly-360M-GGUF

## Resumen

Silly-360M (GGUF), apodado "Mega Brain", es un modelo de generacion de texto de 361.821.120 parametros publicado por OpenSilly dentro de su escalera de modelos OpenSilly V2, como paso intermedio sobre Silly-135M-GGUF. Deriva directamente de HuggingFaceTB/SmolLM2-360M-Instruct de Hugging Face y se distribuye en formato GGUF para ejecutarse en navegador mediante wllama, en linea de comandos con llama.cpp o con Ollama. Su proposito declarado es el entretenimiento y la comedia: un modelo pequeno, privado y ejecutable localmente que produce respuestas absurdas o "silly" de forma deliberada.

El cambio respecto al modelo base no es de entrenamiento, sino de metadatos: la model card indica explicitamente que se trata de una construccion de metadatos sin dano ("zero-damage metadata build"), sin fine-tuning adicional, que conserva el 100 % de los parametros aprendidos de SmolLM2-360M-Instruct, sujeto a la cuantizacion aplicada. Se actualizan dos metadatos del GGUF: el campo `general.name` pasa a `Silly-360M (OpenSilly.com)` y la plantilla de chat por defecto incorpora el system prompt "Your name is Silly AI from OpenSilly.com.".

Es relevante por su perfil de despliegue: con 258 MB en Q4_K_M cabe en cualquier navegador moderno y en hardware muy modesto, y el repositorio completo ocupa 0,7 GB. La licencia Apache-2.0 heredada de SmolLM2 permite redistribucion y uso comercial, aunque el autor restringe el uso previsto al entretenimiento en su seccion de seguridad.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only, heredada de SmolLM2-360M-Instruct (detalles de capas y dimensiones no disponibles en la informacion proporcionada) |
| Parametros totales | 361.821.120 (metadatos del Hub) |
| Parametros activos | No aplica (no es un modelo MoE) |
| Longitud de contexto | No disponible en la informacion proporcionada (heredada de SmolLM2-360M-Instruct) |
| Tipos de cuantizacion | Q4_K_M (258 MB) y Q8_0 (369 MB) |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

La arquitectura es la de HuggingFaceTB/SmolLM2-360M-Instruct, un transformer decoder-only de 361.821.120 parametros. OpenSilly no ha realizado entrenamiento adicional: la model card describe el proceso como "zero-damage metadata build", es decir, una reempaquetado a GGUF con dos modificaciones de metadatos (nombre general y system prompt de la plantilla de chat). No consta informacion sobre composicion del dataset, numero de tokens de entrenamiento, RLHF, DPO ni innovaciones tecnicas propias en la informacion proporcionada; todo ello corresponderia al modelo base de Hugging Face.

Las unicas intervenciones declaradas por el autor son el cambio de `general.name` a `Silly-360M (OpenSilly.com)` y el parcheo de `tokenizer.chat_template` para fijar el system prompt "Your name is Silly AI from OpenSilly.com.". Se ofrecen dos artefactos GGUF: Q4_K_M como opcion por defecto y Q8_0 para precision completa de 8 bits.

## Capacidades

- Generacion de texto conversacional en ingles, heredada de un modelo instruct.
- Respuestas de tono comico y absurdo por diseno del proyecto (no por entrenamiento adicional).
- Ejecucion en navegador mediante `@wllama/wllama`, sin login y con privacidad local.
- Ejecucion en linea de comandos con llama.cpp (`llama-cli -m ... -cnv`) y via Ollama (`ollama run opensilly/silly:360m`).
- Compatibilidad con endpoints compatibles segun las etiquetas del Hub (`endpoints_compatible`).
- Soporte de tool calling / function calling: no disponible.
- Soporte de agentes y razonamiento multi-paso: no disponible.
- Capacidades multilingues: solo ingles.
- Vision, audio, modo pensamiento: no disponibles.

## Casos de uso

- Demo web de chat de entretenimiento: el modelo se integra con wllama en el navegador para ofrecer conversaciones comicas privadas, sin backend ni envio de datos a servidores, gracias a los 258 MB del fichero Q4_K_M.
- Chatbot de broma en canales de comunidad: con `ollama run opensilly/silly:360m` se puede desplegar un bot de Discord, Telegram o IRC que responda con humor absurdo sobre temas triviales.
- Relleno de contenido satirico: generacion de respuestas cortas y disparatadas en foros, chats en directo o aplicaciones de fiesta donde la correccion factual no es un requisito.
- Prototipado de interfaces conversacionales: permite probar un flujo de chat completo y una plantilla de chat personalizada en un portatil sin GPU, antes de migrar a un modelo mayor.
- Educacion y talleres: sirve como ejemplo practico de cuantizacion GGUF, empaquetado de metadatos y despliegue con llama.cpp para ensenar el pipeline de un LLM local.
- Pruebas de infraestructura de inferencia: por su tamano reducido es util para validar integraciones de llama.cpp, Ollama o endpoints compatibles en CI, medir latencias base y verificar plantillas de chat modificadas.
- Juegos y experiencias interactivas de navegador: NPCs o narradores absurdos que corren en el cliente sin coste de servidor ni problemas de privacidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion proporcionada.

## Requisitos de hardware

- VRAM estimada: aproximadamente 0,3-0,4 GB para Q4_K_M (258 MB de pesos mas overhead de contexto y KV cache) y aproximadamente 0,4-0,5 GB para Q8_0 (369 MB de pesos mas overhead). Cifras orientativas basadas en el tamano de los ficheros; no constan mediciones publicadas.
- GPU recomendadas: al ser un modelo de 361.821.120 parametros, cualquier GPU con 2 GB o mas de VRAM es suficiente; tambien funciona en CPU y en WebGPU/WebAssembly via wllama.
- Cabe sin problemas en GPU de consumo de cualquier gama (por ejemplo RTX 3060, RTX 4060, RTX 4090), y tambien en dispositivos de borde y telefonos moviles modernos.
- Opciones de despliegue confirmadas: llama.cpp, Ollama (`opensilly/silly:360m` u `opensilly/silly:mega`) y wllama en navegador. Otras herramientas como vLLM o TGI no se mencionan en la informacion proporcionada.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idiomas | Licencia | Disponibilidad | Rendimiento |
|---|---|---|---|---|---|---|
| OpenSilly/Silly-360M-GGUF | 361.821.120 (GGUF Q4_K_M / Q8_0) | No disponible | en | Apache-2.0 | Hub (GGUF), Ollama, wllama | Sin benchmarks publicados; identico al base de 360M salvo cuantizacion |
| HuggingFaceTB/SmolLM2-360M-Instruct | 361.821.120 | No disponible en la informacion proporcionada | en | Apache-2.0 | Hub (safetensors y GGUF) | Modelo base oficial; benchmarks no incluidos en la informacion proporcionada |
| OpenSilly/Silly-135M-GGUF | No disponible en la informacion proporcionada (inferior, escalon previo) | No disponible | en | No disponible | Hub (GGUF) | Sin benchmarks publicados |

Silly-360M se diferencia de SmolLM2-360M-Instruct unicamente en los metadatos GGUF y en el system prompt por defecto; no aporta mejoras de calidad sobre el modelo base y su interes reside en el empaquetado y en los casos de uso de entretenimiento. Otras alternativas de la misma categoria (modelos instruct en el rango de 100-500 millones de parametros) no estan documentadas en la informacion proporcionada.

## Limitaciones y advertencias

- La model card indica explicitamente: "Entertainment only. Never use Silly AI for medical, legal, financial, safety, or real-world advice." No debe usarse en produccion con fines informativos serios.
- Riesgo de alucinacion alto, propio de un modelo instruct de 361.821.120 parametros; el autor bromea con que "ocasionalmente puede ser correcto".
- Sesgos conocidos: no se documentan sesgos especificos en la informacion proporcionada, pero son los heredados de SmolLM2-360M-Instruct.
- Idiomas: solo ingles; el castellano no esta soportado.
- Contexto: no disponible en la informacion proporcionada; conviene consultar la model card de SmolLM2-360M-Instruct para planificar prompts largos.
- Licencia Apache-2.0: permite uso comercial, redistribucion y modificacion con atribucion; el autor no impone restricciones adicionales en el texto de la model card, aunque su seccion de seguridad limita el uso previsto al entretenimiento.
- No existe fine-tuning propio: la "personalidad" del modelo depende del system prompt por defecto y no de pesos entrenados especificamente, por lo que puede sobrescribirse facilmente.
- Cualquier cambio en la plantilla de chat o en el system prompt anula el comportamiento de marca pretendido.
- Ficheros muy recientes (subidos el 2026-12-24) y sin descargas ni likes registrados en el momento de la consulta; el ecosistema de soporte es minimo.

## Enlaces

- Repositorio en Hugging Face: https://huggingface.co/OpenSilly/Silly-360M-GGUF
- Demo en navegador: https://opensilly.com
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-360M-Instruct
- Escalon previo de la familia: https://huggingface.co/OpenSilly/Silly-135M-GGUF
- Ollama: `ollama run opensilly/silly:360m` (o `opensilly/silly:mega`)
- X / Twitter del autor: https://x.com/opensillycom
- Contacto para reportar casos en los que el modelo sea correcto: https://opensilly.com/contact
- Biblioteca de inferencia en navegador: `@wllama/wllama`
