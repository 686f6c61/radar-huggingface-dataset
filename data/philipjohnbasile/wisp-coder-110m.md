# philipjohnbasile/wisp-coder-110m

## Resumen

Wisp Coder 110M es un modelo de lenguaje especializado en autocompletado de codigo mediante la tecnica de fill-in-the-middle (FIM), desarrollado por el autor independiente philipjohnbasile dentro de la serie "The Wisp Fieldbook". Con 100,7 millones de parametros en el tronco y 108,2 millones al incluir la cabeza de prediccion multi-token (MTP), esta disenado especificamente para completar huecos de codigo entre lineas existentes, no para generacion libre de texto. Su tamano reducido lo orienta a ejecucion local en hardware modesto, con soporte explicito para Apple Silicon a traves de MLX.

La relevancia del modelo radica en su combinacion de dos tecnicas: por un lado, la cabeza de prediccion multi-token que permite generar varios tokens por paso de decodificacion, lo que acelera la inferencia; por otro, su uso como modelo borrador en esquemas de decodificacion especulativa, donde un modelo pequeno propone tokens que un modelo mayor verifica. Con una ventana de contexto de solo 2.048 tokens, el modelo esta claramente acotado al ambito de la edicion de codigo en el editor, no a tareas de razonamiento largo.

Se distribuye bajo licencia Apache 2.0 en formato safetensors y con la libreria transformers, con compatibilidad declarada para text-generation-inference y endpoints. El modelo se declara unicamente para el idioma "code", es decir, contenido de codigo fuente, sin capacidades de lenguaje natural general.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer tipo Llama (tag `llama`) con cabeza de prediccion multi-token (MTP) |
| Parametros totales | 100.682.496 (tronco); 108,2 M incluyendo la cabeza MTP |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 2.048 tokens |
| Tipos de cuantizacion | No disponible (el repo solo contiene pesos safetensors; se menciona soporte MLX) |
| Idiomas soportados | Codigo fuente (`code`) |
| Licencia | Apache 2.0 |
| Formato de pesos | safetensors (transformers); variantes MLX para Apple Silicon |

## Arquitectura y entrenamiento

El modelo sigue una arquitectura transformer de tipo Llama con 100,7 millones de parametros en el tronco principal. Sobre ese tronco se anade una cabeza de prediccion multi-token (MTP) que eleva el total a 108,2 millones y que permite emitir varios tokens por paso de decodificacion. Esta cabeza es el mecanismo que habilita tanto la generacion acelerada como el uso del modelo como borrador en decodificacion especulativa. La ventana de contexto es de 2.048 tokens, coherente con el caso de uso de autocompletado en editor, donde el prefijo y el sufijo relevantes suelen ser cortos.

El entrenamiento esta orientado a fill-in-the-middle: el modelo aprende a rellenar un hueco de codigo dados el prefijo y el sufijo que lo rodean. No se dispone en la informacion proporcionada de datos sobre el numero de tokens de entrenamiento, la composicion del dataset, ni si se aplicaron tecnicas de RLHF o DPO. La model card menciona una edicion posterior de la familia (Wisp 2.1 1.5B Pro) con metricas de "blind Tier-1 EM" del 37,99% y "executable Tier-2A" del 90,0%, pero esas cifras corresponden a otro modelo de la serie, no al 110M aqui descrito.

## Capacidades

- Autocompletado de codigo fill-in-the-middle: completa huecos entre un prefijo y un sufijo dados.
- Prediccion multi-token: la cabeza MTP permite generar varios tokens por paso de decodificacion.
- Uso como modelo borrador en decodificacion especulativa, verificando con un modelo mayor.
- Ejecucion local en Apple Silicon mediante MLX.
- Compatibilidad con text-generation-inference y endpoints compatibles.
- No se documentan capacidades de tool calling, function calling, agentes, vision, audio ni modo de razonamiento extendido.
- No se documentan capacidades multilingues de lenguaje natural; el ambito declarado es codigo.

## Casos de uso

- Autocompletado en el editor: el modelo rellena el hueco entre el codigo ya escrito (prefijo) y el codigo posterior (sufijo) directamente en el IDE, aprovechando su entrenamiento FIM y su contexto de 2.048 tokens.
- Decodificacion especulativa en produccion: se usa como modelo borrador que propone varios tokens por paso, verificados por un modelo mayor, reduciendo la latencia de un asistente de codigo sin sacrificar calidad final.
- Asistente de codigo en local sin GPU dedicada: al tener 100,7 M de parametros, puede ejecutarse en CPU o en Apple Silicon via MLX, lo que permite asistencia de codigo sin enviar el codigo a un servicio externo.
- Relleno de plantillas y scaffolding: completar bloques repetitivos en plantillas de codigo, configuraciones o ficheros de infraestructura donde el prefijo y el sufijo determinan el contenido central.
- Completado en pipelines de CI/CD y herramientas de desarrollo: integrable mediante text-generation-inference o endpoints compatibles para ofrecer sugerencias en herramientas internas de desarrollo.
- Prototipado e investigacion sobre decodificacion especulativa: su tamano y su cabeza MTP lo hacen util como banco de pruebas para estudiar el equilibrio entre velocidad y aceptacion de tokens en esquemas draft-verify.
- Completado en entornos con restricciones de privacidad: al ser Apache 2.0 y ejecutable en local, encaja en organizaciones que no pueden enviar codigo fuente a APIs de terceros.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible para este modelo concreto. Las cifras de la model card (37,99% blind Tier-1 EM, 90,0% executable Tier-2A, 30,4 ms por pulsacion en caliente) corresponden a Wisp-2.1-1.5B-Pro, una edicion posterior de la familia, y no deben atribuirse al 110M.

## Requisitos de hardware

- VRAM estimada: con 100,7 M de parametros en precisión completa (fp32) ocupa aproximadamente 0,4 GB; en bf16/fp16 alrededor de 0,2 GB; en cuantizaciones de 8 o 4 bits, por debajo de 0,15 GB.
- GPU recomendadas: cualquier GPU consumer moderna es suficiente; el modelo cabe holgadamente en RTX 3060, RTX 4090 y similares, e incluso en iGPU.
- Cabe en GPU consumer: si, en practicamente cualquier GPU consumer y en CPU.
- Despliegue: transformers, text-generation-inference, endpoints compatibles y MLX para Apple Silicon. No se documenta soporte explicito de llama.cpp, Ollama o GGUF en la informacion disponible.
- Latencia y throughput: no disponibles para este modelo; la model card solo aporta cifras de latencia para la edicion 1.5B Pro.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Wisp Coder 110M | 100,7 M (108,2 M con MTP) | 2.048 | FIM + MTP + decodificacion especulativa | Apache 2.0 | Hugging Face (transformers, MLX) |
| Modelos FIM de codigo de tamano pequeno (p. ej. variantes de 100-200 M) | ~100-200 M | Variable | FIM | Variable | No disponible en la informacion proporcionada |
| Modelos de autocompletado de mayor tamano (1-7 B) | 1-7 B | 4.096-32.768 | Generacion y FIM | Variable | No disponible en la informacion proporcionada |

No se dispone de datos de benchmarks comparativos en la informacion proporcionada para establecer una comparacion cuantitativa con alternativas concretas.

## Limitaciones y advertencias

- Contexto muy limitado (2.048 tokens): no apto para tareas que requieran razonar sobre ficheros grandes o conversaciones largas.
- Ambito restringido a codigo: no esta pensado para lenguaje natural general ni para tareas de conocimiento.
- No se documentan salvaguardas frente a sesgos; al entrenarse sobre codigo, puede reproducir patrones de estilo y convenciones presentes en los datos.
- Riesgo de alucinacion: como cualquier modelo generativo, puede producir APIs, funciones o identificadores inexistentes; la verificacion en compilacion o tests es imprescindible.
- Tamano reducido: la calidad en tareas complejas sera inferior a la de modelos de varios miles de millones de parametros; su valor esta en la latencia y el coste, no en la precision absoluta.
- Licencia Apache 2.0: permite uso comercial, pero conviene revisar las condiciones del dataset de entrenamiento, no detalladas en la informacion disponible.
- Es un "research checkpoint" segun la model card: no se garantiza estabilidad de API ni soporte a largo plazo.
- No se documentan capacidades de tool calling ni de agentes; no debe asumirse su disponibilidad en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/philipjohnbasile/wisp-coder-110m
- Playground: https://huggingface.co/spaces/philipjohnbasile/wisp-coder-demo
- Coleccion de la familia Wisp: https://huggingface.co/collections/philipjohnbasile/the-wisp-family-fieldbook-series-6b046d3efc921b5ab45b42f5
- Edicion posterior Wisp-2.1-1.5B-Pro MLX: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro-MLX
- Edicion posterior Wisp-2.1-1.5B-Pro BF16: https://huggingface.co/philipjohnbasile/Wisp-2.1-1.5B-Pro
- Playground de Wisp 2.1: https://huggingface.co/spaces/philipjohnbasile/wisp-2-1-demo
- Sitio de la serie: https://wisp.science
