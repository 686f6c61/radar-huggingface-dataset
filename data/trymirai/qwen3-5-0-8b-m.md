# trymirai/Qwen3.5-0.8B-M

## Resumen

Mirai's Qwen3.5-0.8B Medium Quantization (identificador `trymirai/Qwen3.5-0.8B-M`) es una cuantizacion de 4 bits del modelo base Qwen/Qwen3.5-0.8B, publicada por Mirai Labs bajo el nombre comercial de Mirai-M. El objetivo no es otro que reducir el peso y los requisitos de memoria del modelo original para permitir inferencia local eficiente en hardware Apple silicon, manteniendo una divergencia KL baja respecto al modelo sin cuantizar. El checkpoint se distribuye a traves de la libreria propietaria `uzu` y se ejecuta mediante la CLI `mirai`, disponible como paquete Homebrew.

El modelo base pertenece a la familia Qwen3.5 de Alibaba, con 0,8 mil millones de parametros nominales. El checkpoint cuantizado almacena 412.276.096 parametros en safetensors y ocupa 2,2 GB en el repositorio, lo que refleja el uso de pesos de 4 bits con escalas en bfloat16. La licencia es Apache 2.0, heredada del modelo original, lo que permite uso comercial sin restricciones adicionales mas alla de las del modelo base.

La relevancia de esta ficha radica en que Mirai-M se posiciona explicitamente en la frontera de Pareto tamano-divergencia KL: segun el autor, no existe un checkpoint mas pequeno con menor KL en su conjunto de evaluacion. Esa afirmacion, junto con el soporte exclusivo para Apple silicon, define un nicho muy concreto: desarrolladores que quieren ejecutar un modelo conversacional pequeno en un Mac sin depender de GPUs dedicadas ni de servicios en la nube.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (heredada del modelo base Qwen3.5-0.8B; detalles no disponibles en la model card) |
| Parametros totales | 412.276.096 (segun safetensors del checkpoint cuantizado) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | 4-bit asimetrica entera con zero points de 4 bits, escalas bfloat16, group size 32 |
| Idiomas soportados | No disponible |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors |

## Arquitectura y entrenamiento

El checkpoint es una cuantizacion post-entrenamiento (PTQ) seguida de destilacion consciente de cuantizacion (quantization-aware distillation). La cuantizacion es de 4 bits asimetrica con zero points de 4 bits, escalas en bfloat16 y tamano de grupo 32. Para mitigar los valores atipicos en activaciones y pesos, el autor aplica transformadas de Hadamard aleatorias en bloque diagonal (Block-diagonal Random Hadamard Transforms), una tecnica habitual para reducir el error de cuantizacion en modelos transformer.

La arquitectura subyacente es la del modelo Qwen3.5-0.8B original, cuyos detalles completos no se reproducen en esta model card y remiten a la ficha del modelo base. No se especifican en la informacion disponible el numero de tokens de entrenamiento, la composicion del dataset ni si hubo fases de RLHF o DPO en el modelo original. El conjunto de evaluacion empleado por Mirai para medir la divergencia KL se compone de un 45 % de datos publicos de tipo agentico, un 30 % de datos publicos de SFT y contexto largo, y un 25 % de datos privados de chat.

La innovacion principal declarada es la posicion en la frontera de Pareto tamano-KL: el autor afirma que no encontro ningun checkpoint mas pequeno con menor divergencia KL. No se documentan en la informacion disponible tecnicas como decodificacion especulativa o atencion lineal.

## Capacidades

- Generacion de texto conversacional, heredada del modelo base Qwen3.5-0.8B.
- Inferencia local en Apple silicon mediante la CLI `mirai` y la libreria `uzu`.
- Cuantizacion de 4 bits con escalas bfloat16 y group size 32, orientada a reducir el uso de memoria.
- Soporte de tool calling y capacidades agenticas: el conjunto de evaluacion incluye un 45 % de datos publicos de tipo agentico, aunque la model card no detalla funcionalidades concretas.
- Capacidades multilingues: no disponibles en la informacion proporcionada.
- Capacidades especiales (vision, audio, thinking mode): no disponibles en la informacion proporcionada.

## Casos de uso

- Asistente conversacional local en macOS: el modelo se ejecuta con `mirai --model trymirai/Qwen3.5-0.8B-M` tras instalar el paquete Homebrew, lo que permite tener un chatbot privado sin enviar datos a la nube.
- Prototipado rapido de agentes en un Mac: el conjunto de evaluacion incluye datos agenticos, por lo que el checkpoint esta pensado para flujos de varios pasos, aunque la model card no detalla el soporte concreto de function calling.
- Desarrollo de aplicaciones de escritorio con IA embebida: al ocupar 2,2 GB en el repositorio y ejecutarse en Apple silicon, encaja en apps nativas de macOS que necesitan un modelo pequeno sin GPU dedicada.
- Evaluacion comparativa de tecnicas de cuantizacion: investigadores pueden usar este checkpoint como referencia de la frontera tamano-KL de Mirai frente a otras cuantizaciones del mismo modelo base.
- Generacion de texto en entornos con memoria limitada: la cuantizacion de 4 bits con group size 32 reduce el peso del modelo respecto al checkpoint original en bfloat16.
- Fine-tuning o destilacion sobre el checkpoint cuantizado: la licencia Apache 2.0 permite reutilizar los pesos, aunque la cuantizacion puede complicar el reentrenamiento directo.
- Experimentacion con la libreria `uzu`: el repositorio incluye documentacion para compilar desde fuente, lo que permite integrar el runtime en proyectos propios.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card unicamente incluye un grafico de divergencia KL frente al tamano del checkpoint, sin cifras numericas en el texto, y afirma que Mirai-M se encuentra en la frontera de Pareto tamano-KL. No se proporcionan resultados de MMLU, HumanEval, GSM8K ni de otras evaluaciones estandar.

## Requisitos de hardware

- Inferencia soportada exclusivamente en Apple silicon (Mac con chip M1, M2, M3 o M4, segun la model card).
- VRAM estimada: no disponible de forma explicita; el repositorio ocupa 2,2 GB, por lo que la memoria unificada necesaria sera del orden de esa cifra mas el overhead del runtime.
- GPU recomendadas: no aplica en el estado actual; no se documenta soporte para A100, H100 ni RTX 4090.
- Cabe en consumer GPU: no se documenta soporte para GPUs de consumo; el unico backend soportado es Apple silicon.
- Opciones de despliegue: CLI `mirai` (Homebrew) y compilacion desde fuente de la libreria `uzu`. No se documenta soporte para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

No disponible. La informacion proporcionada no incluye datos de rendimiento de modelos comparables, y las diferencias de backend (solo Apple silicon) dificultan una comparacion directa con cuantizaciones estandar como GGUF o GPTQ del mismo modelo base.

## Limitaciones y advertencias

- Soporte exclusivo para Apple silicon: no se puede ejecutar en GPUs NVIDIA, AMD ni en CPU generica segun la model card.
- Dependencia de la libreria propietaria `uzu` y de la CLI `mirai`, lo que limita la portabilidad frente a formatos abiertos como GGUF.
- La cuantizacion de 4 bits introduce perdida de calidad respecto al modelo original; el autor la mide con divergencia KL, pero no publica cifras numericas en el texto.
- No se detallan sesgos conocidos, riesgo de alucinacion ni limitaciones de contexto o idioma en la informacion disponible.
- La licencia Apache 2.0 permite uso comercial, pero se heredan las condiciones del modelo base Qwen3.5-0.8B, cuyo enlace a la licencia se incluye en la model card.
- El checkpoint tiene 970 descargas y 1 like en el momento de la consulta, lo que indica una adopcion muy limitada y poca validacion por parte de la comunidad.
- No se documentan resultados de benchmarks estandar, por lo que no es posible verificar el rendimiento real en tareas concretas.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/trymirai/Qwen3.5-0.8B-M
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B
- Licencia del modelo base: https://huggingface.co/Qwen/Qwen3.5-0.8B/blob/main/LICENSE
- Pagina del producto en Mirai: https://trymirai.com/local-models/alibaba-qwen3-5-0-8b-mirai-mirai-m-4
- Blog de cuantizacion de Mirai: https://trymirai.com/blog/quantization
- Documentacion de `uzu` para compilar desde fuente: https://github.com/trymirai/uzu/blob/how-to/docs/how-to-run-uzu.md
