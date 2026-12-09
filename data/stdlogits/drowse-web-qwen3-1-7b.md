# stdlogits/drowse-web-qwen3-1.7b

## Resumen

drowse-web-qwen3-1.7b es una conversión del modelo Qwen/Qwen3-1.7B de Alibaba Qwen, empaquetada por stdlogits para su ejecución en el navegador a través de WebGPU. No se trata de un checkpoint estándar de Transformers, sino de un conjunto de artefactos compilados con MLC LLM (librería WebAssembly, tokenizer, pesos cuantizados) destinados a la plataforma drowse.ai, que permite leer y dirigir el modelo durante la generación con fines de interpretabilidad.

El modelo hereda la arquitectura transformer densa de Qwen3-1.7B, con pesos en cuantización de 4 bits y cómputo en float32, y ventanas de contexto de 2048 y 4096 tokens. Su relevancia radica en el enfoque: inferencia local en el navegador sin servidor, con ganchos (hooks) de interpretabilidad compilados en la librería del modelo, lo que lo convierte en una pieza poco habitual dentro del ecosistema open source.

El repositorio incluye además el "core geometry pack" (estadísticas neutras y variedades de conceptos por defecto), mientras que los instrumentos de análisis (lentes R, lentes S y packs de unidades) se distribuyen en un repositorio separado. La licencia es mixta por componente y requiere revisión específica para uso comercial.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer denso (base: Qwen3-1.7B) |
| Parametros totales | 1.700 millones (modelo base Qwen3-1.7B) |
| Parametros activos | no aplica (modelo denso) |
| Longitud de contexto | 2048 y 4096 tokens |
| Tipos de cuantizacion | q4f32_1 (pesos 4 bits, computo float32) |
| Idiomas soportados | no disponible |
| Licencia | mixed-artifact-licenses (por componente, ver LICENSES.md) |
| Formato de pesos | artefactos MLC LLM para WebGPU (no safetensors/GGUF estándar) |

## Arquitectura y entrenamiento

El modelo subyacente es Qwen3-1.7B, un transformer denso de 1.700 millones de parámetros desarrollado por Alibaba Qwen. La conversión realizada por stdlogits aplica la receta de compilación de MLC LLM (con TVM y WebLLM parcheados) para producir una librería WebAssembly ejecutable en WebGPU, con el ABI de hooks `block-sites-v5` y el perfil `standard-v4` del runtime `drowse-web-runtime-v2`. Los pesos se almacenan en cuantización q4f32_1.

No se dispone en la información proporcionada de detalles sobre el dataset de entrenamiento original, el número de tokens, ni sobre etapas de RLHF o DPO. La innovación técnica destacable no está en el entrenamiento, sino en el empaquetado: la librería compilada incluye ganchos de drowse que permiten inspeccionar y dirigir la generación en tiempo real desde el navegador. El repositorio registra la trazabilidad completa mediante `drowse-build.json` (commit base de MLC LLM, hashes de overlays del compilador) y `hosted-artifacts.json` (digests SHA-256 por fichero).

## Capacidades

- Generación de texto conversacional, heredada del modelo base Qwen3-1.7B.
- Ejecución local en el navegador mediante WebGPU, sin necesidad de servidor de inferencia.
- Lectura e intervención sobre el modelo durante la generación (interpretabilidad y steering) gracias a los hooks compilados.
- Soporte de contexto de 2048 y 4096 tokens según la variante desplegada.
- Capacidades multilingües: no disponibles en la información proporcionada.
- Soporte de tool calling, agentes o multi-step reasoning: no disponible para esta conversión.
- Modo thinking, visión o audio: no disponible para esta conversión.

## Casos de uso

- Demostraciones de interpretabilidad en el navegador: la inclusión de hooks `block-sites-v5` permite visualizar y manipular activaciones internas mientras el modelo genera, sin infraestructura de servidor.
- Aplicaciones de chat privadas en cliente: al ejecutarse íntegramente en WebGPU, los datos del usuario no salen del dispositivo, lo que resulta adecuado para prototipos de asistentes con requisitos de privacidad.
- Investigación educativa sobre mecánica interna de LLM: el core geometry pack con estadísticas neutras y variedades de conceptos facilita experimentos reproducibles sobre representaciones internas.
- Prototipado rápido de interfaces conversacionales: la integración vía drowse.ai con catálogo firmado y verificación SHA-256 simplifica la distribución de demos web.
- Experimentos de steering conductual: la capacidad de dirigir el modelo durante la generación permite probar intervenciones sobre estilo o contenido en entornos controlados.
- Evaluación de viabilidad de LLM en el borde: sirve para medir latencia y consumo de recursos de un modelo de 1.7B cuantizado a 4 bits en hardware de cliente con WebGPU.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 2,1 GB; con pesos de 4 bits y cómputo float32, se requiere un navegador con WebGPU y memoria de GPU suficiente para alojar los pesos y el estado de inferencia (cifra exacta no disponible).
- GPU recomendadas: no disponible; depende de la implementación WebGPU del navegador.
- Compatibilidad con GPU de consumo: previsiblemente sí en GPUs integradas y dedicadas recientes con soporte WebGPU, aunque no se confirma en la información proporcionada.
- Opciones de despliegue: exclusivamente a través de drowse.ai y su runtime `drowse-web-runtime-v2`; no es compatible con vLLM, llama.cpp, Ollama ni TGI al no ser un checkpoint estándar.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Formato | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| drowse-web-qwen3-1.7b | 1.700 M | 2048 / 4096 | Artefactos MLC LLM WebGPU | Mixta por componente | Solo vía drowse.ai |
| Qwen/Qwen3-1.7B | 1.700 M | no disponible en esta ficha | Safetensors (Transformers) | Ver licencia del modelo base | Hugging Face |
| Otros modelos 1-2B para navegador (p. ej. conversiones MLC/WebLLM) | variable | variable | Artefactos MLC LLM | variable | Hugging Face / WebLLM |

La comparación directa con alternativas de la misma categoría (modelos pequeños ejecutables en navegador) no está disponible con datos verificables en la información proporcionada.

## Limitaciones y advertencias

- No es un checkpoint de Transformers: no puede cargarse con `AutoModelForCausalLM` ni con herramientas estándar de inferencia.
- La instalación está restringida a drowse.ai, que fija cada descarga a una revisión inmutable y verifica digests SHA-256; no hay instalación manual documentada.
- La licencia es mixta por componente (`mixed-artifact-licenses`); es imprescindible revisar LICENSES.md antes de cualquier uso comercial, ya que las condiciones pueden variar entre pesos, tokenizer y librería compilada.
- El contexto máximo es de 4096 tokens, inferior al de muchos modelos contemporáneos, lo que limita tareas de documento largo.
- No se documentan idiomas soportados ni evaluación de sesgos o alucinación para esta conversión concreta.
- El modelo base Qwen3-1.7B es de pequeña escala; cabe esperar menor fiabilidad en razonamiento complejo y matemáticas que modelos mayores.
- El rendimiento depende del soporte WebGPU del navegador y del hardware del cliente, con variabilidad difícil de caracterizar sin datos publicados.
- El repositorio tiene un uso muy reducido (26 descargas, 0 likes), lo que limita la validación comunitaria.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/stdlogits/drowse-web-qwen3-1.7b
- Repositorio de instrumentos: https://huggingface.co/stdlogits/drowse-web-qwen3-1.7b-instruments
- Modelo base: https://huggingface.co/Qwen/Qwen3-1.7B/tree/70d244cc86ccca08cf5af4e1e306ecf908b1ad5e
- Plataforma drowse.ai: https://drowse.ai
- Repositorio drowse: https://github.com/stdlogits/drowse
- Repositorio de la edición web: https://github.com/stdlogits/drowse.ai
- Licencias por componente: https://huggingface.co/stdlogits/drowse-web-qwen3-1.7b/blob/main/LICENSES.md
