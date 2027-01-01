# zooai/zen6-nano-4b

## Resumen

`zooai/zen6-nano-4b` es una distribucion cuantizada en GGUF del modelo multimodal `zenlm/zen6-nano-4b`, publicada por Zoo Labs Foundation como parte de su linea "Zoo Edition" para investigacion abierta en DeAI y DeSci. El paquete combina un modelo de lenguaje cuantizado con cuantizacion ternaria (`PTQ1_0`, 1,75 bits por peso), dos proyectores de vision alternativos (`mmproj`) y un drafter especulativo `DFlash2` en BF16, todo en cuatro ficheros que suman 3.567.292.704 bytes.

El modelo resuelve tareas de `image-text-to-text` conversacional con enfasis en flujos agenticos: soporta llamadas a herramientas (`tool-calling`), integracion con `mcp` (Model Context Protocol) y razonamiento en multiples pasos. Su relevancia inmediata reside en el formato de pesos: la mayor parte de los tensores se almacena en PTQ1_0 (ternario a 1,75 bpw), lo que reduce el modelo de lenguaje a unos 949 MB y permite ejecutarlo en hardware muy modesto, a costa de exigir un runtime con soporte explicito de ese formato.

Segun los metadatos del Hub, el modelo declara 782.004.736 parametros de pesos completos, mientras que la model card se refiere al paquete como "Zen 6 Mini 4B"; esta discrepancia entre el nombre comercial y los metadatos no queda aclarada en la informacion disponible.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | no disponible (modelo multimodal image-text-to-text con drafter especulativo DFlash2; no se detalla el backbone) |
| Parametros totales | 782.004.736 (metadatos del Hub; la model card usa la denominacion comercial "4B") |
| Parametros activos | no disponible |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | PTQ1_0 (ternario, 1,75 bpw) para 201 de 426 tensores; FP32 para los 225 restantes; BF16 y Q8_0 en proyectores de vision; BF16 en el drafter |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (4 ficheros; 3.567.292.704 bytes en total) |

Desglose de ficheros del repositorio:

| Fichero | Rol | Bytes |
|---|---|---:|
| `zen6-nano-4b-DFlash2-BF16.gguf` | Drafter especulativo | 1.575.278.432 |
| `zen6-nano-4b-PTQ1_0.gguf` | Modelo de lenguaje | 949.550.144 |
| `zen6-nano-4b-mmproj-BF16.gguf` | Proyector de vision | 675.569.344 |
| `zen6-nano-4b-mmproj-Q8_0.gguf` | Proyector de vision | 366.894.784 |

## Arquitectura y entrenamiento

La informacion disponible no detalla la arquitectura del backbone (transformer, MoE, hibrido u otra), ni el numero de tokens de entrenamiento, ni la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. Lo que si se documenta es la composicion del artefacto GGUF: el modelo de lenguaje almacena 201 de sus 426 tensores en formato PTQ1_0 (cuantizacion post-entrenamiento ternaria a 1,75 bits por peso) y los 225 restantes en FP32, una mezcla mixta que busca comprimir las capas mas sensibles preservando precision en el resto.

El paquete incorpora dos elementos tecnicos destacables. Por un lado, dos proyectores de vision alternativos (BF16 y Q8_0), lo que permite elegir entre mayor fidelidad visual o menor huella de memoria. Por otro, un drafter especulativo independiente `DFlash2` en BF16 de 1,57 GB, pensado para decodificacion especulativa junto al modelo de lenguaje; su tamano supera al del propio modelo cuantizado, por lo que la ganancia de velocidad debe valorarse frente al coste de VRAM adicional. La model card indica que la certificacion de formatos emparejados ("paired-format certification") permanece sin verificar.

## Capacidades

- Generacion de texto conversacional multi-turno en el pipeline `image-text-to-text`.
- Comprension de imagenes mediante proyector de vision (dos variantes: BF16 y Q8_0).
- Llamada a herramientas y funciones (`tool-calling`), con etiquetas del Hub que mencionan `mcp` para integracion con servidores Model Context Protocol.
- Flujos agenticos y razonamiento en multiples pasos, segun las etiquetas `agentic` y `tool-calling`.
- Decodificacion especulativa mediante el drafter `DFlash2` incluido.
- Compatibilidad con endpoints (etiqueta `endpoints_compatible` del Hub).
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Modo de razonamiento explicito ("thinking mode"): no disponible.

## Casos de uso

- Agentes locales con herramientas: el modelo puede ejecutar bucles de llamada a funciones sobre servidores MCP en una maquina de escritorio, ya que el modelo de lenguaje cuantizado ocupa menos de 1 GB y deja margen para el resto del stack.
- Asistentes sobre documentos e imagenes: la combinacion de proyector de vision y pipeline image-text-to-text permite extraer informacion de capturas, formularios o diagramas en aplicaciones de escritorio sin depender de la nube.
- Automatizacion de atención al cliente en entornos air-gapped: al ser Apache-2.0 y ejecutable en local, encaja en despliegues con requisitos de soberania de datos donde no se admite enviar conversaciones a terceros.
- Prototipado rapido de pipelines agenticos en investigacion: el paquete GGUF con drafter incluido permite medir latencias y tasas de acierto de la decodificacion especulativa en hardware consumer antes de escalar a un modelo mayor.
- Clasificacion y enrutado de consultas con salida estructurada: el soporte de tool calling facilita generar JSON validado para derivar peticiones a otros servicios o modelos.
- Educacion e investigacion reproducible: los ficheros SHA256SUMS y el informe de evaluacion incluido permiten reproducir una instantanea concreta del modelo en experimentos academicos de DeAI y DeSci.
- Evaluacion de cuantizacion ternaria: util como banco de pruebas para comparar calidad frente a FP32/BF16 en un modelo pequeno antes de aplicar PTQ1_0 a modelos mayores.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un `eval_report.json` incluido en el repositorio, pero no se han facilitado sus cifras.

## Requisitos de hardware

- Modelo de lenguaje: 949.550.144 bytes (aproximadamente 0,95 GB) en PTQ1_0; es el componente que debe residir en memoria para la inferencia base.
- Proyector de vision: 675.569.344 bytes en BF16 o 366.894.784 bytes en Q8_0, segun la variante elegida.
- Drafter especulativo: 1.575.278.432 bytes en BF16; es opcional y representa el mayor consumo individual del paquete si se usa decodificacion especulativa.
- Huella total si se cargan los cuatro ficheros: aproximadamente 3,6 GB, lo que cabe holgadamente en cualquier GPU consumer con 8 GB de VRAM (RTX 3060, RTX 4060, RTX 4070) y en GPUs de gama alta (RTX 4090, A100, H100) sin ninguna restriccion.
- Sin drafter, el modelo de lenguaje mas proyector Q8_0 suma unos 1,3 GB, por lo que cabe en GPUs de 4 GB e incluso en inferencia en CPU con RAM suficiente.
- Opciones de despliegue: la libreria declarada es `gguf`, por lo que el runtime debe soportar el formato PTQ1_0; no se especifica compatibilidad con llama.cpp, Ollama, vLLM o TGI en la informacion disponible.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| `zooai/zen6-nano-4b` | 782.004.736 (metadatos) | no disponible | Apache-2.0 | GGUF con PTQ1_0, BF16, Q8_0 | Multimodal, tool calling, drafter especulativo incluido |
| `zenlm/zen6-nano-4b` (base) | no disponible | no disponible | Apache-2.0 | no disponible | Modelo canonico del que deriva este finetune cuantizado |
| `zenlm/zen6-nano-4b-mlx` | no disponible | no disponible | no disponible | MLX 4-bit | Paquete separado para el ecosistema MLX |

No se dispone de datos de rendimiento ni de contexto de los modelos comparables, ni de otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- La cuantizacion PTQ1_0 (ternaria, 1,75 bpw) implica una perdida de precision notable frente a los pesos originales; la model card no reporta la degradacion medida respecto al modelo base.
- El runtime debe soportar PTQ1_0 de forma explicita: 201 de los 426 tensores usan ese formato, por lo que herramientas GGUF que no lo reconozcan no podran cargar el modelo correctamente.
- La model card advierte de que la certificacion de formatos emparejados permanece sin verificar, lo que deja dudas sobre la consistencia entre el modelo de lenguaje, los proyectores y el drafter.
- Riesgo de alucinacion: no se han publicado evaluaciones de fidelidad ni de tasas de error en la informacion disponible.
- Idiomas soportados: no disponibles, por lo que no puede garantizarse el rendimiento en castellano ni en otros idiomas.
- Longitud de contexto: no disponible; no debe asumirse una ventana amplia para casos de uso con documentos largos.
- Sesgos conocidos: no documentados en la informacion proporcionada.
- Licencia Apache-2.0: permite uso comercial, pero deben respetarse las atribuciones indicadas en el fichero NOTICE del repositorio base.
- Aunque el pipeline es image-text-to-text, el paquete no incluye pipeline de audio ni de video segun los ficheros listados.

## Enlaces

- Repositorio Hugging Face: https://huggingface.co/zooai/zen6-nano-4b
- Modelo base: https://huggingface.co/zenlm/zen6-nano-4b
- Paquete MLX: https://huggingface.co/zenlm/zen6-nano-4b-mlx
- Lista de checksums: https://huggingface.co/zenlm/zen6-nano-4b/raw/main/SHA256SUMS
- Licencia: https://huggingface.co/zenlm/zen6-nano-4b/raw/main/LICENSE
- Atribuciones: https://huggingface.co/zenlm/zen6-nano-4b/raw/main/NOTICE
- Sitio de Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Plataforma Zoo Network: https://zoo.network
