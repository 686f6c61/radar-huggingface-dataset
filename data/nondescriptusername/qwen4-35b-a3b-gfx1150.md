# nondescriptusername/Qwen4-35B-A3B-gfx1150

## Resumen

Qwen4-35B-A3B-gfx1150 es un paquete de despliegue para Loom (runtime de ROCm) que empaqueta el GGUF cuantizado Q4_K_M del modelo Qwen4-35B-A3B, un modelo de arquitectura Mixture-of-Experts con 35.000 millones de parametros totales y aproximadamente 3.000 millones activos por token. Lo publica el usuario nondescriptusername sobre el checkpoint base loom-fun/Qwen4-35B-A3B-GGUF y esta especificamente optimizado para GPUs AMD gfx1150 (Strix Point, APUs de la familia Ryzen AI).

El paquete no modifica los pesos: proporciona los programas Loom, la configuracion del tokenizador y los ficheros de configuracion necesarios para servir el modelo mediante `loom-serve` con una API compatible con OpenAI. Su relevancia radica en que habilita la inferencia local de un MoE de 35B en hardware AMD de gama integrada usando memoria del sistema a traves de GTT, con decodificacion especulativa MTP activada por defecto y una ventana de contexto configurable de hasta 262.144 tokens por peticion (limitada a 32.768 en el preset `chat` dentro del presupuesto de 28,5 GB de memoria).

La licencia es MIT y el modelo esta pensado para entornos de desarrollo e investigacion que necesiten un LLM de razonamiento con tool calling en equipos de 64 GB de RAM sin GPU dedicada de gran VRAM.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Mixture-of-Experts (MoE) tipo transformer, segun la nomenclatura A3B del checkpoint base |
| Parametros totales | 35.000 millones (35B) |
| Parametros activos | aproximadamente 3.000 millones (3B) |
| Longitud de contexto | 262.144 tokens por peticion (32.768 en el preset `chat` con presupuesto de 28,5 GB) |
| Tipos de cuantizacion | Q4_K_M (GGUF) |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | GGUF (empaquetado en ficheros `*weights.loom` para Loom) |

## Arquitectura y entrenamiento

El checkpoint base es un modelo Mixture-of-Experts con 35B de parametros totales y unos 3B activos por token, lo que reduce el coste computacional por token frente a un denso del mismo tamano. La informacion disponible no detalla el numero de expertos, la composicion del dataset de entrenamiento, el numero de tokens vistos ni si se aplicaron tecnicas de RLHF o DPO; esos datos corresponden al modelo original Qwen4-35B-A3B y no se reproducen en la model card del paquete.

La innovacion tecnica de este paquete es el soporte de decodificacion especulativa mediante Multi-Token Prediction (MTP) con profundidad 3, activada por defecto en `loom-serve`. El runtime Loom ejecuta los programas compilados (`program/*.loom`) sobre la GPU AMD gfx1150 accediendo a memoria del sistema a traves de GTT, con slabs de pesos (64 MiB) y de estado (8 MiB) y un pool de memoria elastico. El preset `chat` reserva 28,5 GB de `--memory_bytes`.

## Capacidades

- Generacion de texto y razonamiento con modo thinking activado por defecto; se desactiva con `chat_template_kwargs: {"enable_thinking": false}` y admite `reasoning_effort` en niveles low, high y xhigh (por defecto high).
- Tool calling y function calling con formato OpenAI (`tools` y `tool_calls`).
- Razonamiento multi-paso y uso como agente dentro de flujos con llamadas a herramientas.
- Decodificacion especulativa MTP con profundidad 3 para reducir latencia por token.
- API compatible con OpenAI en `/v1/chat/completions`, con parametros de muestreo: `temperature` (1.0 por defecto), `top_p` (0.95), `top_k` (20), `seed`, `min_p`, `presence_penalty`, `frequency_penalty` y `repeat_penalty`.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Entrada de imagen: el modelo original la soporta, pero Loom no la implementa en este paquete.

## Casos de uso

- Asistente de razonamiento local en equipos AMD Strix Point: el modelo puede ejecutarse en una APU con 64 GB de RAM usando memoria GTT, sin necesidad de GPU dedicada, gracias al empaquetado Loom y al preset `chat`.
- Generacion de codigo con tool calling: la API OpenAI-compatible permite integrar el modelo en pipelines de CI/CD o editores que envien `tools` y consuman `tool_calls` para ejecutar acciones sobre el repositorio.
- Agentes multi-paso con contexto largo: la ventana de hasta 262.144 tokens por peticion (32.768 en el preset `chat`) permite mantener historiales extensos de conversacion o documentos completos en tareas de analisis.
- Analisis de documentos extensos: con 32.768 tokens en el preset por defecto se pueden procesar contratos, informes o codigo fuente de decenas de miles de tokens en una sola peticion.
- Prototipado de aplicaciones LLM en desarrollo: el servidor `loom-serve` expone un endpoint compatible con OpenAI, por lo que clientes existentes (SDKs de OpenAI, frameworks de agentes) funcionan sin cambios.
- Evaluacion de decodificacion especulativa MTP: el paquete incluye `REPORT.md` con mediciones y evidencia de gates, util para investigadores que quieran reproducir o comparar el rendimiento de MTP en gfx1150.
- Inferencia de un MoE de 35B en memoria unificada: util para laboratorios que quieran probar modelos grandes en hardware de consumo AMD con cuantizacion Q4_K_M.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card menciona un fichero `REPORT.md` con mediciones y evidencia de gates del paquete, pero no se incluyen cifras concretas de MMLU, HumanEval, GSM8K ni de throughput o latencia en el texto proporcionado.

## Requisitos de hardware

- Equipo con 64 GB de RAM como minimo (requisito explicito de la model card).
- GPU AMD gfx1150 (Strix Point); el acceso a memoria se realiza via GTT, que Linux limita por defecto a la mitad de la RAM. Hay que ampliarlo a 27 GiB con `sudo amd-ttm --set 27` (paquete `amd-debug-tools` en Ubuntu) y reiniciar.
- Limite de memoria bloqueada ilimitado: `echo '* - memlock unlimited' | sudo tee /etc/security/limits.d/90-memlock.conf` y volver a iniciar sesion.
- Presupuesto de memoria del servidor: 28,5 GB con `--memory_bytes=28500000000` en el preset `chat`; la variante Nix usa `--memory_bytes=48gib`.
- Slabs configurables: `--weight_slab_bytes=64mib` y `--state_slab_bytes=8mib`, con `--pool_backing=elastic`.
- Despliegue mediante `loom-serve` (instalacion con `pipx install "hrx-loom[hf]==0.3.0"` o via Nix con `nix run .#loom-serve`).
- Concurrencia: 1 peticion concurrente y 64 pendientes.
- Latencia y throughput estimados: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No se dispone de datos de rendimiento del modelo base Qwen4-35B-A3B ni de alternativas comparables en la informacion proporcionada, por lo que no es posible establecer una comparativa cuantitativa fiable. Como referencia estructural, el paquete comparte categoria (MoE de ~35B con ~3B activos en GGUF Q4_K_M) con otros modelos de la familia Qwen de ese perfil, pero no se aportan cifras de parametros, contexto, benchmarks ni licencia de esos modelos en la documentacion disponible.

| Modelo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Qwen4-35B-A3B-gfx1150 (este paquete) | 35B totales / ~3B activos | 262.144 tokens | MIT | Hugging Face, runtime Loom |
| Alternativas comparables | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- El paquete esta ligado a hardware AMD gfx1150 (Strix Point) y al runtime Loom; no es un GGUF generico para llama.cpp, Ollama o vLLM.
- La entrada de imagen no esta soportada por Loom, aunque el modelo original si la admite.
- El preset `chat` limita la ventana efectiva a 32.768 tokens dentro del presupuesto de 28,5 GB, muy por debajo de los 262.144 tokens que anuncia la configuracion.
- Solo admite 1 peticion concurrente, lo que limita su uso en produccion con trafico simultaneo.
- Requiere ajustes del sistema operativo (limite de GTT y memlock) antes de funcionar; sin ellos el servidor fallara al reservar memoria.
- La cuantizacion Q4_K_M introduce perdida de precision frente al modelo en punto flotante; no se han publicado mediciones de esa degradacion.
- Riesgo de alucinacion y sesgos: no hay informacion especifica en la model card; son riesgos inherentes a los LLM y deben evaluarse en el caso de uso concreto.
- Idiomas soportados no documentados; no se puede garantizar calidad multilingue sin evaluacion previa.
- El modelo tiene 0 descargas y 0 likes en el momento de la ficha, por lo que no existe validacion comunitaria del paquete.
- La licencia MIT se aplica al paquete; conviene verificar la licencia del checkpoint base loom-fun/Qwen4-35B-A3B-GGUF antes de uso comercial.

## Enlaces

- Hugging Face del paquete: https://huggingface.co/nondescriptusername/Qwen4-35B-A3B-gfx1150
- Checkpoint base: https://huggingface.co/loom-fun/Qwen4-35B-A3B-GGUF
- Repositorio Loom / ROCm: https://github.com/ROCm/hrx-system
