# stdlogits/drowse-web-qwen35-2b-base

## Resumen

`stdlogits/drowse-web-qwen35-2b-base` es un artefacto derivado de Qwen 3.5 2B Base (modelo base de Qwen) empaquetado por stdlogits para drowse.ai, una aplicación de interpretabilidad en navegador que ejecuta el modelo en el dispositivo mediante WebGPU. No es un checkpoint estándar de Transformers: el repositorio contiene pesos cuantizados en 4 bits (formato `q4f32_1` de MLC LLM), el tokenizador y un "core geometry pack" con estadísticas neutras y variedades de conceptos por contexto, que drowse utiliza para leer y dirigir el modelo en el residual stream durante la generación.

El modelo es un base model de 2B parámetros orientado a completación cruda (*raw completion*), sin ajuste conversacional ni de instrucciones. Su relevancia radica en que demuestra un flujo de despliegue alternativo: inferencia local en navegador con WebGPU, verificación de integridad por SHA-256 y trazabilidad de artefactos, pensado para investigación en interpretabilidad más que para uso productivo general.

Al ser un artefacto específico de una aplicación (no un checkpoint reutilizable), su contexto efectivo está fijado en 2048 tokens y su licencia es mixta por componente, con los pesos derivados de Qwen 3.5 2B Base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (heredada de Qwen 3.5 2B Base; detalles de atención no disponibles) |
| Parametros totales | 2B (según el modelo base Qwen 3.5 2B Base) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2048 tokens |
| Tipos de cuantizacion | 4 bits en pesos (`q4f32_1`), cómputo en float32, cuantización MLC LLM |
| Idiomas soportados | No disponible |
| Licencia | Mixta por componente (`mixed-artifact-licenses`), ver LICENSES.md |
| Formato de pesos | MLC LLM (artefacto de navegador para el motor melatonin/WebGPU), no safetensors/GGUF estándar |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen 3.5 2B Base, un transformer de 2B parámetros. El artefacto publicado no aporta detalles sobre el entrenamiento del modelo base (número de tokens, composición del dataset, uso de RLHF/DPO): esa información corresponde a la model card de Qwen y no está incluida en la información disponible.

Lo distintivo de este repositorio es el pipeline de empaquetado: los pesos son la cuantización de 4 bits de MLC LLM (`q4f32_1`, pesos en 4 bits con cómputo en float32), leídos tal cual por el motor melatonin. Además, incluye un "core geometry pack" cuyas variedades (manifolds) se ajustan en melatonin mediante el script `webui/scripts/build-hosted-whitener.mjs` del repositorio `stdlogits/drowse.ai`, con digests listados en `hosted-pack-artifacts.json`. Este pack permite a drowse leer el residual stream y dirigir la generación; el repositorio no incluye lens ni units packs. El tamaño del repo es de 1.2 GB.

## Capacidades

- Generación de texto en modo completación cruda (base model, sin instrucciones ni chat).
- Lectura y direccionamiento del residual stream mediante el core geometry pack (estadísticas neutras y variedades de conceptos por contexto), orientado a interpretabilidad.
- Ejecución en dispositivo vía WebGPU con el motor melatonin.
- Verificación de integridad: descargas fijadas a una revisión inmutable con comprobación de SHA-256 por archivo.
- Soporte de tool calling, agentes, razonamiento multi-paso, visión o audio: no disponible en la información proporcionada.
- Capacidades multilingües: no disponible.

## Casos de uso

- Investigación en interpretabilidad en navegador: cargar el artefacto en drowse.ai para inspeccionar el residual stream y las variedades de conceptos mientras el modelo genera, sin necesidad de infraestructura GPU propia.
- Experimentos de direccionamiento (*steering*) de la generación: usar el core geometry pack para modificar conceptos en tiempo de inferencia y observar el efecto en las completaciones.
- Demos educativas de mecánica interna de transformers: mostrar en un navegador cómo se representan conceptos en el residual stream de un modelo de 2B parámetros con contexto de 2048 tokens.
- Evaluación de despliegue WebGPU: medir latencia y viabilidad de inferencia local en navegador con pesos de 4 bits y cómputo float32 usando melatonin.
- Reproducibilidad de artefactos: servir como ejemplo de cadena de suministro verificable (revisión inmutable, digests SHA-256, licencias por componente) para publicar modelos derivados.
- Prototipado de completación de texto sin servidor: integrar el artefacto en flujos de drowse.ai para tareas de completación corta (hasta 2048 tokens) completamente en cliente.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada: el repo pesa 1.2 GB; los pesos en 4 bits de un modelo de 2B ocupan aproximadamente 1-1.5 GB, más overhead de cómputo float32 y del geometry pack.
- GPU recomendadas: no disponible específicamente; el requisito es un navegador con soporte WebGPU.
- Cabe en GPU de consumo: sí, previsiblemente en cualquier GPU con WebGPU y al menos ~2 GB de memoria disponible; no se especifican modelos concretos.
- Opciones de despliegue: motor melatonin (WebGPU) a través de drowse.ai; no es un checkpoint de Transformers, por lo que vLLM, llama.cpp, Ollama o TGI no aplican tal cual.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stdlogits/drowse-web-qwen35-2b-base | 2B | 2048 | MLC LLM 4-bit (WebGPU) | Mixta por componente | Hugging Face + drowse.ai |
| Qwen/Qwen3.5-2B-Base | 2B | No disponible en esta ficha | Transformers (safetensors) | Licencia de Qwen | Hugging Face |
| Otros artefactos WebGPU de 2B | No disponible | No disponible | MLC LLM / WebGPU | Variable | No disponible |

El modelo base Qwen 3.5 2B Base es la alternativa directa si se necesita un checkpoint estándar para fine-tuning o despliegue en servidor; este artefacto está optimizado exclusivamente para el runtime de drowse.

## Limitaciones y advertencias

- Es un base model: no sigue instrucciones ni mantiene formato conversacional; produce completaciones crudas.
- Contexto limitado a 2048 tokens, insuficiente para tareas de contexto largo.
- No es un checkpoint de Transformers: no se puede cargar con `AutoModelForCausalLM`; requiere el motor melatonin o el flujo de drowse.ai.
- Licencia mixta por componente (`mixed-artifact-licenses`): es obligatorio revisar LICENSES.md antes de cualquier uso, incluido el comercial; las condiciones de Qwen 3.5 2B Base se heredan para los pesos.
- Sesgos y riesgo de alucinación: no documentados en la información disponible; al ser un base model de 2B, cabe esperar alucinación y errores factuales.
- Idiomas soportados no documentados.
- El repositorio tiene 5 descargas y 0 likes: ecosistema mínimo, sin validación comunitaria.
- Depende de un ecosistema propietario/de proyecto concreto (drowse/melatonin); la continuidad del soporte no está garantizada.

## Enlaces

- Hugging Face: https://huggingface.co/stdlogits/drowse-web-qwen35-2b-base
- Modelo base: https://huggingface.co/Qwen/Qwen3.5-2B-Base/tree/b1485b2fa6dfa1287294f269f5fb618e03d52d7c
- Aplicación drowse.ai: https://drowse.ai
- Motor melatonin: https://github.com/stdlogits/melatonin
- Repositorio drowse: https://github.com/stdlogits/drowse
- Repositorio drowse.ai: https://github.com/stdlogits/drowse.ai
- Licencias: https://huggingface.co/stdlogits/drowse-web-qwen35-2b-base/blob/main/LICENSES.md
