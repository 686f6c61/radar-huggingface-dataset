# wassname/self-lens-qwen3.6-27b

## Resumen

Self-Lens es un conjunto de artefactos de interpretabilidad mecanística y steering de activaciones para el modelo base Qwen/Qwen3.6-27B, publicado por el autor wassname (Michael J. Clark). No es un modelo generativo entrenado desde cero, sino una colección de operadores Jacobianos de trayectoria KV de rango completo (lags largos, de 64 a 128 tokens y hasta 256 en algunas variantes), eigendescomposiciones por capa y 602 vectores de steering unitarios calibrados con dosis específicas (`alpha_think` y `alpha_ans`) para cada modo. Se construye sobre el marco Jacobian Lens de Ostrow et al. (2026).

El problema que resuelve es la falta de herramientas reproducibles para inspeccionar y controlar la dinámica interna de modelos de razonamiento de gran tamaño: permite mapear modos de auto-steering en el espacio de activaciones y aplicar intervenciones controladas durante la generación. Su relevancia radica en que ofrece operadores de rango completo (matrices 5120x5120 en bfloat16) en lugar de aproximaciones de bajo rango, junto con un explorador interactivo con 379 demos calibradas.

El repositorio ocupa 0,7 GB y contiene pesos en safetensors y PyTorch, con licencia MIT. El modelo base asociado es Qwen/Qwen3.6-27B, de 27.000 millones de parámetros, aunque la ficha del repositorio no documenta arquitectura, contexto ni idiomas del modelo base.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Artefactos de interpretabilidad sobre Qwen/Qwen3.6-27B (operadores Jacobianos de trayectoria KV, vectores de steering); arquitectura del modelo base no disponible |
| Parametros totales | No disponible para el modelo base; los artefactos incluyen matrices de 5120x5120 y 602 vectores de dimension D=5120 |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (los artefactos se distribuyen en float32 y bfloat16) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | safetensors y PyTorch (.pt) |

## Arquitectura y entrenamiento

El repositorio no entrena un modelo de lenguaje, sino que deriva operadores de interpretabilidad a partir de Qwen/Qwen3.6-27B. Los artefactos principales son: `multilayer_kv_n512.pt`, con eigendescomposiciones, normas, rangos efectivos y cosenos de mitad dividida de las 56 capas de escritura (N=512, 16 chunks); `M_key_layers_n512.safetensors`, con operadores medios exactos de rango completo 5120x5120 en bfloat16 para las capas L16, L24, L32 y L48; `think_vs_answer_n48_l32.safetensors`, con operadores L32 separados por fase (corto, think y answer, N=48); y `multilag_n8_l32.safetensors`, con operadores de transferencia de lag en cuatro octavas (1-8, 16-32, 64-128, 128-256) más un modo Nyquist de 64.

Los 602 vectores de steering de `modes.safetensors` están indexados por coordenadas canónicas del explorador (por ejemplo `L32:hankel1+`, `L32:hubsink2+`, `L32:infgrow5+`, `L32:dcint1-`, `L32:sym+4+`) y cada uno incluye una dosis calibrada `alpha_think` y `alpha_ans` en `modes.json`. La calibración se define al 0,67x del umbral de ruptura (breakdown). La construcción de los operadores promedia sobre 512 prompts y se apoya en el marco Jacobian Lens de Ostrow et al. (2026). No hay datos sobre el entrenamiento del modelo base (número de tokens, composición del dataset, RLHF/DPO) en la información disponible.

## Capacidades

- Aplicación de steering de activaciones sobre Qwen3.6-27B mediante hooks en capas concretas, usando los vectores y dosis calibradas del repositorio.
- Exploración interactiva de 379 demos calibradas mediante el mapa web del proyecto.
- Análisis de eigendescomposiciones, rangos efectivos y cosenos de mitad dividida por capa para estudiar la dinámica KV.
- Separación de operadores por fase de razonamiento (think frente a answer) en la capa L32.
- Análisis multiescala de lags de atención (de 1-8 a 128-256 tokens) con operadores de transferencia.
- No se documentan capacidades de generación, tool calling, agentes o multilingüismo propias; dependen íntegramente de las capacidades del modelo base Qwen3.6-27B, no detalladas en la información disponible.

## Casos de uso

- Investigación en interpretabilidad mecanística: extraer los operadores de rango completo y las eigendescomposiciones para estudiar cómo se propagan representaciones KV a lo largo de 56 capas y con lags de hasta 256 tokens.
- Control de estilo de razonamiento en producción experimental: aplicar el hook de steering con `alpha_think` durante la fase de razonamiento para modular el comportamiento del modelo sin reentrenar pesos.
- Experimentos de seguridad y alineamiento: comparar las fases think y answer mediante los operadores `M_think_L32` y `M_answer_L32` para identificar direcciones asociadas a cambios de comportamiento.
- Reproducción de resultados académicos: validar el marco Jacobian Lens de Ostrow et al. (2026) sobre un modelo de 27B con los datos y scripts del repositorio.
- Exploración interactiva para docencia o divulgación: usar el mapa web con 379 demos para mostrar cómo coordenadas concretas (por ejemplo `L32:hankel1+`) alteran la generación de Qwen3.6-27B.
- Análisis multiescala de atención: utilizar los operadores de lag por octava para estudiar qué componentes atienden a información reciente frente a información distante en la capa L32.
- Ingeniería de prompts asistida: seleccionar modos calibrados según el objetivo (razonamiento o respuesta) y aplicar la dosis recomendada en el pipeline de inferencia.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- VRAM para el modelo base Qwen3.6-27B en bfloat16: aproximadamente 54 GB solo para pesos, más memoria para KV cache y activaciones; no se documenta en la información disponible.
- El repositorio de artefactos ocupa 0,7 GB, pero el quickstart requiere cargar Qwen3.6-27B completo con `device_map="auto"`.
- GPU recomendadas: no disponibles en la información; por tamaño del modelo base, se requiere hardware de clase A100/H100 de 80 GB o varias GPU consumer de 24 GB en paralelo.
- No cabe en una GPU consumer individual en bfloat16 sin cuantización, y no se documentan variantes cuantizadas.
- Opciones de despliegue: el quickstart usa `transformers` con `AutoModelForCausalLM`, `device_map="auto"` y `register_forward_hook`; no se documentan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

No se dispone de información sobre proyectos comparables de steering e interpretabilidad para modelos de razonamiento de 27B en la información proporcionada. El único marco de referencia citado es Jacobian Lens de Ostrow et al. (2026), del que este repositorio es una instancia aplicada a Qwen3.6-27B.

| Proyecto | Modelo base | Tipo de artefacto | Licencia | Disponibilidad |
|---|---|---|---|---|
| Self-Lens (wassname) | Qwen/Qwen3.6-27B | Operadores Jacobianos KV y 602 vectores de steering | MIT | Hugging Face y GitHub |
| Jacobian Lens (Ostrow et al., 2026) | No disponible | Marco metodológico | No disponible | No disponible |
| Alternativas equivalentes | No disponible | No disponible | No disponible | No disponible |

## Limitaciones y advertencias

- Los vectores y dosis (`alpha_think`, `alpha_ans`) están calibrados específicamente para Qwen/Qwen3.6-27B; no son transferibles a otros modelos sin recalibración.
- La dosis calibrada se define al 0,67x del umbral de ruptura, por lo que superar ese valor puede degradar la coherencia de la generación.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta; no hay evidencia pública de validación independiente.
- No se documentan sesgos, tasas de alucinación ni comportamiento multilingüe de los artefactos ni del modelo base en la información disponible.
- El quickstart requiere descargar el modelo base completo de 27B, con los requisitos de hardware y cómputo asociados.
- La licencia MIT del repositorio cubre los artefactos, pero el uso de Qwen3.6-27B queda sujeto a la licencia del modelo base, no detallada en la información disponible.
- La información del modelo base (contexto, idiomas, cuantizaciones) no está disponible en la ficha, lo que impide evaluar límites operativos concretos.

## Enlaces

- Hugging Face: https://huggingface.co/wassname/self-lens-qwen3.6-27b
- Explorador interactivo: https://wassname.github.io/self-lens/
- Código y apéndice matemático: https://github.com/wassname/self-lens
- Modelo base: https://huggingface.co/Qwen/Qwen3.6-27B
- Referencia metodológica citada: Ostrow et al. (2026), Jacobian Lens (sin enlace en la información disponible)
