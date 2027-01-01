# zooai/zen6-nano-4b-mlx

## Resumen

Zen 6 Nano 4B MLX 4-bit es una distribucion cuantizada de un modelo de lenguaje denso de 4.000 millones de parametros de la familia Zen 6, publicado por Zoo Labs Foundation a partir del checkpoint canonico `zenlm/zen6-nano-4b-mlx`. El modelo se deriva de la arquitectura "Zen 6 Nano 4B Multimodal Hybrid Gated DeltaNet Transformer" (32 capas, dimension oculta de 2.560), que combina mecanismos de atencion con Gated DeltaNet en un diseno hibrido orientado a inferencia local con ventanas de contexto muy largas.

Resuelve el problema del despliegue en dispositivo (edge): el peso original en BF16 de 16 bits se recuantiza a MLX affine 4-bit con `group_size=64`, reduciendo el espacio en disco a 4,19 GB repartidos en dos shards `.safetensors`. Su ventana de contexto de hasta 262.144 tokens lo hace util para tareas de contexto largo sin depender de GPU de centro de datos, y su licencia Apache 2.0 permite uso comercial y modificaciones sin restricciones relevantes.

La relevancia actual es doble: por un lado, la cuantizacion especifica para Apple Silicon (libreria MLX) facilita ejecutar modelos de 4B en memoria unificada de portatiles y equipos de escritorio Mac; por otro, la familia Zen 6 se distribuye como modelo abierto con enfoque DeAI/DeSci, lo que convierte a esta ficha en un punto de partida para investigacion reproducible y evolucion federada.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Zen 6 Nano 4B Multimodal Hybrid Gated DeltaNet Transformer (transformer hibrido con Gated DeltaNet) |
| Parametros totales | 4B (denso, multimodal texto + vision) |
| Parametros activos | no disponible (modelo denso, no MoE) |
| Longitud de contexto | hasta 262.144 tokens |
| Tipos de cuantizacion | MLX affine 4-bit con `group_size=64`; el autor enlaza ademas pesos ternarios GGUF en la variante Zen 6 Mini 4B |
| Idiomas soportados | ingles, chino y multilingue (segun etiquetas de la model card) |
| Licencia | Apache 2.0 |
| Formato de pesos | MLX 4-bit en dos shards `.safetensors` (4,19 GB) |

## Arquitectura y entrenamiento

La arquitectura declarada es un transformer hibrido con Gated DeltaNet, con 32 capas y un tamano de capa oculta de 2.560. El diseno multimodal cubre texto y vision (por lo que se infiere una torre de vision integrada), y la incorporacion de Gated DeltaNet sugiere mecanismos de atencion lineal con estado recurrente, pensados para sostener ventanas de contexto de hasta 262.144 tokens sin el coste cuadratico de una atencion completa tradicional. En terminos de distribucion, el modelo es una cuantizacion de un checkpoint canonico de 16 bits en BF16; la model card no detalla si la cuantizacion se aplico mediante calibracion o cuantizacion afin solo por pesos, aunque el campo `group_size=64` indica cuantizacion de tipo afin por grupos.

No hay informacion disponible sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se emplearon tecnicas de alineacion como RLHF o DPO en el checkpoint original. La model card indica que esta es una edicion de distribucion abierta (Zoo Labs Foundation) derivada del checkpoint canonico `zenlm/zen6-nano-4b-mlx`, con relacion `finetune`/`base_model_relation: finetune` respecto de ese maestro, pero no documenta que modulos se ajustaron ni con que datos. Tampoco se describen innovaciones adicionales como decodificacion especulativa o modos de razonamiento extendido mas alla de las menciones arquitectonicas.

## Capacidades

- Generacion de texto en formato conversacional y de un solo turno, con pipeline `text-generation`.
- Capacidad multimodal declarada (texto + vision) a nivel de arquitectura, aunque no hay ejemplos ni evaluaciones en la model card.
- Contexto largo de hasta 262.144 tokens, adecuado para documentos extensos, repositorios y conversaciones multi-turno largas.
- Soporte multilingue limitado a ingles y chino segun las etiquetas; el resto de idiomas no se documenta explicitamente.
- Compatibilidad con inferencia en Apple Silicon mediante `mlx-lm` y con el servidor `hanzo-engine` del autor (`hanzo-engine serve --model zooai/zen6-nano-4b-mlx`).
- No hay informacion disponible sobre tool calling, function calling, uso como agente o razonamiento multi-paso.
- No hay informacion disponible sobre imagenes, audio ni modos de razonamiento extendido con etiquetas think.

## Casos de uso

- Asistente de escritorio en portatil Mac: el modelo, con 4,19 GB en MLX 4-bit, se carga en memoria unificada de Apple Silicon y permite responder preguntas y resumir documentacion sin conexion a la nube; la ausencia de requisitos de GPU dedicada lo hace viable en equipos con 8-16 GB de RAM.
- Analisis de documentos largos: con 262.144 tokens de contexto se pueden procesar contratos, manuales tecnicos o expedientes completos en una sola pasada, reduciendo la necesidad de fragmentacion y recuperacion externa.
- Generacion y revision de contenido bilingue ingles-chino: util en equipos con documentacion o comunicacion en ambos idiomas, donde se necesita un modelo que mantenga calidad en las dos lenguas declaradas.
- Prototipado de funciones de vision: al ser una arquitectura multimodal texto + vision, sirve para experimentar con tareas como descripcion de imagenes o lectura de capturas en un entorno local; conviene validar la calidad de la vision antes de llevarlo a produccion.
- Inferencia en dispositivos con restricciones de red o privacidad: su ejecucion 100% local evita enviar datos sensibles a servicios externos, un requisito habitual en entornos sanitarios, juridicos o de investigacion.
- Investigacion reproducible y despliegue en agregados: la licencia Apache 2.0 y el flujo de descarga con verificacion `shasum -a 256 -c SHA256SUMS` facilitan replicar resultados y distribuir copias verificadas en entornos de investigacion federada.
- Chatbot cuantizado en entornos educativos: al ser un modelo pequeno, se puede integrar en aulas o plataformas internas para ensenar conceptos de LLM y cuantizacion en Apple Silicon sin gran infraestructura.
- Servicio de procesamiento batch en Mac Studio o Mac Pro: con `hanzo-engine serve` se puede exponer una API local para tareas programadas de resumen, clasificacion y generacion de informes, aprovechando la memoria unificada del chip.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: al ser un modelo cuantizado a MLX 4-bit con 4,19 GB en disco, la huella de memoria de pesos es de aproximadamente 4-5 GB, mas el estado de contexto y la cache KV. Con 262.144 tokens de contexto, el estado puede crecer de forma significativa, por lo que conviene dimensionar la memoria disponible del equipo (16 GB de memoria unificada o mas si se usan contextos muy largos).
- Hardware objetivo: chips de Apple Silicon (series M1 a M4 y variantes Pro, Max y Ultra). En esos sistemas MLX puede usar memoria unificada y no discrimina entre RAM y VRAM.
- En GPU Nvidia no es la via de despliegue soportada: la cuantizacion MLX esta disenada para Metal y no es directamente compatible con CUDA. Para GPU NVIDIA habria que recuantizar desde el checkpoint BF16 original o usar la variante GGUF enlazada.
- Opciones de despliegue oficiales: `mlx-lm` para inferencia de linea de comandos y `hanzo-engine` para servir el modelo como endpoint. Otras herramientas no aparecen documentadas.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Cuantizacion | Idiomas | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| zooai/zen6-nano-4b-mlx | 4B denso | 262.144 tokens | MLX 4-bit | en, zh, multilingue | Apache 2.0 | Hugging Face (esta ficha) |
| zenlm/zen6-nano-4b-mlx | 4B denso | 262.144 tokens | MLX 4-bit (checkpoint canonico) | en, zh | Apache 2.0 | Hugging Face (enlazado por el autor) |
| zenlm/zen6-nano-4b | no disponible en la informacion | no disponible | ternario GGUF | no disponible | no disponible | Hugging Face (referencia del autor) |

No se dispone de datos de benchmarks para comparar el rendimiento efectivo frente a estos u otros modelos de la misma categoria.

## Limitaciones y advertencias

- Sesgos conocidos: no hay informacion publicada; al haberse entrenado principalmente en ingles y chino, es de esperar sesgo cultural y linguistico hacia esos dos idiomas.
- Riesgo de alucinacion: como cualquier LLM de 4B, no se ha evaluado su tasa de alucinacion en la informacion disponible; conviene validar salidas criticas.
- Limitaciones de contexto e idioma: aunque la arquitectura declara 262.144 tokens, no hay evaluaciones de calidad en contextos largos. El soporte multilingue esta limitado en la practica a ingles y chino segun las etiquetas; el espanol no figura como idioma soportado explicitamente.
- Capacidades multimodales: aunque la arquitectura es multimodal, no hay ejemplos, demos ni documentacion de como se usan las entradas de vision; no se debe asumir la calidad de esas capacidades.
- Licencia: Apache 2.0 permite uso comercial, modificacion y redistribucion, con obligacion de conservar avisos y la licencia. La model card menciona un fichero NOTICE con atribuciones adicionales, que debe revisarse antes de redistribuir.
- Restricciones de plataforma: la cuantizacion es exclusiva de Apple Silicon (MLX); no funcionara en GPU NVIDIA/AMD ni en CPU general sin una recuantizacion previa.
- Datos incompletos: el recuento de parametros aparece marcado como no verificado en los metadatos de Hugging Face; el tamano de 4B procede del nombre y la model card, no de una verificacion independiente.
- Condiciones de la edicion: la model card indica que esta es una distribucion de investigacion de Zoo Labs Foundation derivada de otro repositorio; si se requiere el checkpoint canonico o un soporte oficial, conviene acudir al repositorio `zenlm/zen6-nano-4b-mlx`.

## Enlaces

- Hugging Face: https://huggingface.co/zooai/zen6-nano-4b-mlx
- Checkpoint canonico: https://huggingface.co/zenlm/zen6-nano-4b-mlx
- Variante GGUF ternaria: https://huggingface.co/zenlm/zen6-nano-4b
- Licencia: https://huggingface.co/zenlm/zen6-nano-4b-mlx/raw/main/LICENSE
- NOTICE: https://huggingface.co/zenlm/zen6-nano-4b-mlx/raw/main/NOTICE
- Zen LM: https://zenlm.io
- Hanzo AI: https://hanzo.ai
- Zoo Labs Foundation: https://zoo.ngo
- Zoo Network: https://zoo.network
