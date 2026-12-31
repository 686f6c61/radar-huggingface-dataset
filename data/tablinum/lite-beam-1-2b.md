# tablinum/Lite-Beam-1.2B

## Resumen

Lite-Beam 1.2B es una cuantización GGUF de precisión mixta del modelo LiquidAI/LFM2.5-1.2B-Instruct, publicada por tablinum el 19 de octubre de 2026 y actualizada el 30 de diciembre de 2026. No es un modelo entrenado desde cero: el autor construye un mapa de tensores hecho a mano (tensor map) que asigna cuantizaciones distintas a cada capa, protegiendo los tensores sensibles y comprimiendo el resto. El resultado es un modelo de chat de 1,17 mil millones de parámetros que ocupa 542 MiB en disco.

Su relevancia radica en la eficiencia: con 3,89 bits por peso (bpw) iguala estadísticamente al cuantizado estándar Q3_K_M de llama.cpp (que ocupa un 5,3 % más, 0,559 GiB frente a 0,529 GiB) en un banco de 2.500 preguntas de opción múltiple, y ofrece además una variante de 4,80 bpw cuyo rendimiento es indistinguible del modelo base en F16. Está pensado para inferencia totalmente offline en equipos modestos: unos 0,66 GiB de VRAM a 2.048 tokens de contexto y 217 tokens por segundo en una GPU de portátil de 6 GiB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Heredada del modelo base LiquidAI/LFM2.5-1.2B-Instruct; artefacto GGUF para llama.cpp (arquitectura de pesos no detallada en la informacion disponible) |
| Parametros totales | 1.170.340.608 (1,17 B) |
| Parametros activos | no disponible (no MoE) |
| Longitud de contexto | 2.048 tokens usados en los benchmarks; longitud maxima oficial no disponible |
| Tipos de cuantizacion | GGUF de precision mixta: mapa de tensores propio con dos variantes medidas, 3,89 bpw y 4,80 bpw; atencion V fijada en Q5_K, embeddings en Q4_K o superior y primer y ultimo bloque un escalon por encima; llama.cpp Q3_K_M citado solo como referencia |
| Idiomas soportados | ingles |
| Licencia | LFM Open License v1.0 (etiqueta Hub: other) |
| Formato de pesos | GGUF (libreria llama.cpp) |

## Arquitectura y entrenamiento

El modelo es un artefacto derivado: tablinum parte de LiquidAI/LFM2.5-1.2B-Instruct y genera los pesos GGUF mediante un mapa de tensores construido manualmente, no con la cuantización por defecto de llama.cpp. La regla de asignacion exige un suelo minimo de calidad en los tensores sensibles (V de atencion en Q5_K en todas las capas, embeddings en Q4_K o mejor, primer y ultimo bloque con un escalon extra) y aplica el escalon mas bajo seguro al resto de pesos. Se indica el uso de imatrix en las etiquetas del repositorio. El mapa de tensores exacto y su hash se distribuyen en el repositorio para permitir reconstruir el archivo byte a byte.

No se detalla la arquitectura interna del modelo base (tipo de bloque, atencion, norma) ni datos de entrenamiento propios: al ser una cuantizacion, no ha habido preentrenamiento, ajuste fino ni RLHF adicionales por parte del autor. La informacion disponible menciona dos escalones medidos de extremo a extremo (3,89 bpw y 4,80 bpw), ambos evaluados frente al mismo modelo en F16 y frente al Q3_K_M estandar sobre 2.500 items de opcion multiple de MMLU-Pro, GPQA y BBH.

## Capacidades

- Generacion de texto conversacional en ingles con formato de prompt de chat, segun su condicion de modelo instruct.
- Razonamiento y resolucion de preguntas de opcion multiple: es la tarea medida en los benchmarks (MMLU-Pro, GPQA, BBH).
- Redaccion de respuestas extensas frente a un tamano de archivo reducido, segun la propia descripcion del autor ("half a gigabyte, full-size answers").
- Compatibilidad con endpoints al estilo OpenAI a traves de llama-server y de la herramienta terrabeam.
- Posible ampliacion de conocimiento mediante inyeccion de pasajes de una biblioteca externa (funcion de terrabeam que anade pasajes a cada pregunta) y memoria persistente con la opcion --memory long-term.
- Inferencia completamente offline en CPU o GPU de gama baja.
- Soporte de tool calling, agentes, vision, audio o modo de razonamiento explicito: no disponible en la informacion proporcionada.

## Casos de uso

- Asistente de chat local para portatiles y equipos de sobremesa sin conexion: el archivo de 542 MiB cabe en memoria y en una GPU de 6 GiB (0,659 GiB de VRAM pico a 2.048 tokens de contexto), por lo que puede servir un chat multirrondo en ingles sin conexion a red.
- Atencion al cliente y FAQ en entornos aislados: con 2.048 tokens de contexto y 217 tokens por segundo en GPU de portatil, es util para responder consultas frecuentes en ingles en centros de datos internos o redes air-gapped.
- Clasificacion y enrutado de texto: el protocolo de evaluacion del propio autor (respuesta forzada de un token entre A y J) demuestra que el modelo puede emplearse para clasificacion de categorias discretas con muy poca memoria.
- Generacion asistida de texto en aplicaciones de escritorio: su tamano permite incrustarlo en una aplicacion de escritorio o en un contenedor sin GPU y usar CPU (153 tokens/s de prefill y 48 de decodificacion en 12 hilos).
- Evaluacion de modelos de terceros: al publicarse el mapa de tensores, el hash y los resultados por item, sirve como entorno reproducible para comparar estrategias de cuantizacion en un modelo pequeno.
- RAG ligero con biblioteca externa: la herramienta terrabeam anade pasajes a cada pregunta para suplir la capacidad de conocimiento de un modelo de 1,2 B, de modo que puede usarse como generador de respuestas sobre una base documental local en ingles.
- Prototipado sobre CPU: con decodificacion de 48 tokens/s en 12 hilos, permite iterar en pipelines de evaluacion a bajo coste antes de pasar a un modelo mayor.

## Benchmarks y rendimiento

El autor publica un banco congelado de 2.500 preguntas con respuesta en letra extraidas de MMLU-Pro, GPQA y BBH, evaluadas con llama-server -ngl 99, 2.048 tokens de contexto, 12 hilos y respuesta forzada de un token. Los datos completos de la tabla aparecen truncados en la informacion disponible; se indican los valores presentes:

| Variante | bpw | Tamano | Aciertos / 2500 | Diferencia frente a Q3_K_M | p-valor |
|---|---|---|---|---|---|
| Lite-Beam 3.89 | 3,89 | 0,529 GiB | 641 | +0,0044 de exactitud | 0,60 |
| Q3_K_M estandar de llama.cpp | no disponible | 0,559 GiB | 630 | referencia | no disponible |
| Lite-Beam 4.80 frente a F16 | 4,80 | no disponible | no disponible | indistinguible del F16 | 0,081 |

Retencion medida frente a la ejecucion del mismo modelo en F16 sobre los mismos items, con intervalos de confianza por bootstrap. No se han publicado resultados de benchmarks en la informacion disponible mas alla de los anteriores.

## Requisitos de hardware

- VRAM pico a 2.048 tokens de contexto: 0,659 GiB con la variante de 3,89 bpw y 0,783 GiB con la de 4,80 bpw (medidas en una GPU de portatil de 6 GiB).
- Tamano en disco: 542 MiB para la variante de 3,89 bpw; el repositorio completo ocupa 1,3 GB, lo que incluye los dos escalones.
- GPUs recomendadas: el benchmark se ejecuto con -ngl 99; la carga completa en una RTX 3060, RTX 4060 o similar de 6 GiB es posible. No se especifican modelos de gama alta (A100, H100, RTX 4090) porque el modelo no los necesita.
- Cabe holgadamente en cualquier GPU consumer actual (>6 GiB) y en CPU: 153 tokens/s de prefill y 48 tokens/s de decodificacion en un portatil de 12 hilos.
- Rendimiento en GPU: 217 tokens/s en una GPU de portatil de 6 GiB.
- Opciones de despliegue: llama.cpp y llama-server; Ollama, LM Studio y vLLM mediante el modo proxy de terrabeam (--format tablinum); API estilo OpenAI en http://127.0.0.1:8080/v1.
- Instalacion: el autor distribuye un instalador (install.sh en Linux/macOS, install.ps1 en Windows) que descarga el archivo adecuado y la compilacion correspondiente de llama.cpp.

## Comparativa con modelos similares

| Modelo | Parametros | Formato | Tamano | Contexto | Licencia |
|---|---|---|---|---|---|
| Lite-Beam 1.2B (3,89 bpw) | 1,17 B | GGUF | 0,529 GiB | 2.048 en evaluacion | LFM Open License v1.0 |
| Q3_K_M de LFM2.5-1.2B-Instruct | 1,17 B | GGUF | 0,559 GiB | no disponible | LFM Open License v1.0 |
| LFM2.5-1.2B-Instruct (F16) | 1,17 B | safetensors (no detallado) | no disponible | no disponible | LFM Open License v1.0 |

La comparativa disponible se limita al propio linaje del modelo: Lite-Beam iguala al Q3_K_M estandar con un 5,3 % menos de bytes y, en la variante de 4,80 bpw, se situa estadisticamente al nivel del base en F16 (p = 0,081). No se dispone de datos frente a modelos de otros autores del mismo tamano.

## Limitaciones y advertencias

- Solo admite ingles; no se declara soporte de otros idiomas.
- Es una cuantizacion de un modelo de 1,2 B: la perdida de precision es acotada pero existente, y la variante de 3,89 bpw tiene un suelo de calidad fijado por diseño (V en Q5_K, embeddings en Q4_K), no una garantia de equivalencia exacta con el F16.
- La evaluacion se limita a opcion multiple sobre MMLU-Pro, GPQA y BBH; no hay datos publicados sobre generacion abierta, codigo, matematicas de formato libre ni tool calling.
- Riesgo de alucinacion propio de un modelo de este tamano; el autor recomienda anadir pasajes de una biblioteca para compensar el conocimiento limitado.
- La licencia es LFM Open License v1.0, no una licencia permisiva estandar: es necesario revisar sus terminos antes de un uso comercial.
- La longitud de contexto maxima oficial no esta documentada; la evaluacion se hizo a 2.048 tokens.
- El modelo se distribuye exclusivamente en GGUF y dependiente de llama.cpp o de la herramienta terrabeam; el instalador remoto se ejecuta con curl o irm piped a shell, lo que conviene revisar antes de usarlo en produccion.
- Las cifras de rendimiento y acierto provienen del propio autor publicador, sin verificacion independiente.

## Enlaces

- Hugging Face: https://huggingface.co/tablinum/Lite-Beam-1.2B
- Modelo base: https://huggingface.co/LiquidAI/LFM2.5-1.2B-Instruct
- Web del autor: https://tablinum.co/
- LinkedIn del equipo: https://www.linkedin.com/company/tablinum/
- Repositorio terrabeam: https://github.com/chadstthomas-svg/terrabeam
- Guia de integraciones (Open WebUI, Claude Code, Cursor): https://github.com/chadstthomas-svg/terrabeam/blob/master/docs/harnesses.md
- Instalador Linux/macOS: https://raw.githubusercontent.com/chadstthomas-svg/terrabeam/master/install.sh
- Instalador Windows: https://raw.githubusercontent.com/chadstthomas-svg/terrabeam/master/install.ps1
