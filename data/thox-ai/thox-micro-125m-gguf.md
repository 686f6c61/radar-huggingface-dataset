# Thox-ai/thox-micro-125m-GGUF

## Resumen

Thox-micro-125m-GGUF es la distribucion en formato GGUF del modelo base Thox-ai/thox-micro-125m, un modelo de lenguaje entrenado desde cero por THOX.ai LLC (123,5 millones de parametros) dentro de su linea de investigacion de modelos pequenos. Este repositorio concreto no contiene pesos nuevos: empaqueta el modelo base en cuatro cuantizaciones GGUF (F16, Q8_0, Q4_K_M y Q4_0) para su ejecucion con llama.cpp y Ollama en dispositivos locales y de borde.

Su relevancia es practica: se trata de un modelo de completado de texto de muy bajo coste computacional, disenado para el stack propietario de THOX (ThoxOS, MeshStack) y para hardware de gama baja, incluidos dispositivos con tan solo 2 GB de presupuesto de memoria para modelos. El archivo Q4_0 ocupa 81 MB, lo que lo situa en la categoria de modelos que caben holgadamente en cualquier movil, Raspberry Pi o equipo de escritorio modesto.

Es importante subrayar que es un modelo base, no instruido ni alineado para seguridad: no soporta formato conversacional y debe usarse con prompts de completado simple. Su licencia Apache-2.0 permite uso comercial sin restricciones adicionales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only (detalles no disponibles) |
| Parametros totales | 123.587.328 (123M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible |
| Tipos de cuantizacion | F16, Q8_0, Q4_K_M, Q4_0 |
| Idiomas soportados | Ingles (entrenamiento mayoritariamente en ingles) |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF (llama.cpp); modelo base en safetensors |

## Arquitectura y entrenamiento

La model card indica que el modelo se entreno desde cero ("from-scratch") por THOX.ai LLC, sin partir de ningun modelo base externo, como parte de su linea de investigacion de modelos pequenos. No se especifica la arquitectura interna mas alla de tratarse de un modelo de lenguaje de 123M de parametros ni se detalla el numero de tokens de entrenamiento, la composicion del corpus ni si se aplicaron tecnicas de RLHF o DPO. La card afirma que el corpus y el procedimiento son los descritos en la ficha en el momento del lanzamiento, pero esa descripcion no aporta cifras concretas.

Un detalle tecnico relevante es que la dimension de la capa FFN es 2048, divisible por 32, lo que permite generar la cuantizacion Q4_0 con llama.cpp. El repositorio incluye un archivo SHA256SUMS.txt para verificar la integridad de los pesos descargados.

## Capacidades

- Generacion de texto por completado (modelo base, no instruido): no soporta plantillas de chat ni turnos de conversacion.
- Completado de texto local y de baja latencia en dispositivos de borde.
- Capacidad multilingue limitada: entrenado principalmente en ingles, con calidad inferior en otros idiomas.
- No se documenta soporte de tool calling, function calling ni razonamiento multi-paso.
- No se documenta modo thinking, vision, audio ni otras capacidades multimodales.
- Integracion con llama.cpp, Ollama y el stack THOX (ThoxOS, MeshStack) para despliegue local-first.

## Casos de uso

- Autocompletado en editores de texto y entradas de formulario en dispositivos de gama baja: el archivo Q4_0 de 81 MB permite inferencia en tiempo real en moviles y equipos sin GPU dedicada, ofreciendo sugerencias de continuacion de texto con latencia minima.
- Procesamiento de texto en el borde sin conectividad: al ejecutarse con llama.cpp en dispositivos con 2 GB de memoria disponible, puede realizar tareas de completado y transformacion de texto en entornos sin red, manteniendo los datos en el dispositivo.
- Prototipado rapido de pipelines de generacion de texto: su reducido tamano permite iterar sobre prompts y flujos de completado en un portatil convencional antes de escalar a modelos mayores.
- Filtrado y clasificacion ligera de texto: mediante prompts de completado disenados para producir etiquetas o continuaciones cortas, util en preprocesamiento de datos a gran escala donde el coste por inferencia es critico.
- Educacion e investigacion sobre modelos de lenguaje: sirve como caso de estudio de un modelo entrenado desde cero a escala reducida, con cuantizaciones verificables mediante SHA-256, para experimentos de interpretabilidad o docencia.
- Componente dentro de arquitecturas de enjambre o mesh: la card lo situa dentro de MeshStack y ThoxOS como modulo de completado local en una red de dispositivos coordinados, donde cada nodo ejecuta el modelo de forma autonoma.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card indica explicitamente que no hay ningun resultado GATE49 de THOX publicado para este modelo.

## Requisitos de hardware

- VRAM/RAM estimada para inferencia: aproximadamente 0,08 GB (Q4_0 y Q4_K_M), 0,12 GB (Q8_0) y 0,23 GB (F16), segun los tamanos de archivo publicados.
- Cabe en cualquier GPU de consumo, incluida la gama integrada; no requiere GPU dedicada.
- Dispositivos THOX compatibles segun la card: ThoxAir (presupuesto de 2 GB), ThoxMini y ThoxClip (7 GB), ThoxUltra (10 GB) y ThoxKey (ejecucion en host con 4 GB o mas de RAM).
- Opciones de despliegue: llama.cpp (llama-cli), Ollama (`ollama run hf.co/Thox-ai/thox-micro-125m-GGUF:Q4_K_M`) y descarga via `hf download`.
- Latencia y throughput estimados: no disponibles.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Licencia | Formato | Notas |
|---|---|---|---|---|---|
| Thox-micro-125m | 123M | no disponible | Apache-2.0 | GGUF, safetensors | Entrenado desde cero; solo ingles; modelo base |
| SmolLM-135M (HuggingFaceTB) | 135M | 2.048 tokens | Apache-2.0 | safetensors, GGUF | Modelo base pequeno con contexto documentado |
| Qwen2.5-0.5B | 494M | 32.768 tokens | Apache-2.0 | safetensors, GGUF | Mayor tamano y contexto, multilingue |

No se dispone de datos de rendimiento comparativo para thox-micro-125m en la informacion proporcionada, por lo que la comparativa se limita a parametros, licencia y disponibilidad.

## Limitaciones y advertencias

- Modelo base sin alineacion de seguridad: no debe desplegarse como asistente publico sin barreras de proteccion adicionales.
- Fiabilidad factica baja por su escala (123M de parametros); riesgo alto de alucinacion. Verificar cualquier respuesta importante.
- Entrenado principalmente en ingles; el rendimiento en otros idiomas es notablemente inferior.
- Sin soporte de chat ni instrucciones: usar unicamente con prompts de completado.
- La cuantizacion degrada la precision; los archivos de menor numero de bits (Q4_0) pierden mas calidad que Q8_0 o F16.
- La card excluye explicitamente usos medicos, legales, financieros, de seguridad critica y el control no supervisado de dispositivos fisicos sin un paso de confirmacion.
- No se documenta la longitud de contexto soportada, lo que impide garantizar el comportamiento en entradas largas.
- Aunque la licencia es Apache-2.0, la marca y el ecosistema THOX (ThoxOS, MeshStack) son propietarios de THOX.ai LLC.

## Enlaces

- Repositorio GGUF en Hugging Face: https://huggingface.co/Thox-ai/thox-micro-125m-GGUF
- Modelo base: https://huggingface.co/Thox-ai/thox-micro-125m
- Whitepapers y datasets de THOX: https://huggingface.co/datasets/Thox-ai/thox-whitepapers
- Catalogo de modelos THOX: https://www.thox.ai/models
- Sitio oficial: https://www.thox.ai
