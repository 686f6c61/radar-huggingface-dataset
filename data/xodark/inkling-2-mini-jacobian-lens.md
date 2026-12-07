# Xodark/inkling-2-mini-jacobian-lens

## Resumen

Inkling 2 Mini Jacobian Lens es un artefacto de interpretabilidad publicado por el usuario Xodark sobre el modelo base thinkingmachines/Inkling-2-Mini. No se trata de un modelo de lenguaje entrenado para generar texto, sino de un conjunto de matrices jacobianas promediadas que permiten leer los estados ocultos intermedios de un transformer con bucles (looped transformer) y proyectarlos al espacio de logits. El objetivo es hacer interpretabilidad mecanicista sobre las pasadas internas del modelo base, algo que una simple logit lens (con matriz identidad) no permite con precision.

El modelo base Inkling-2-Mini ejecuta las capas 6 a 17 tres veces, lo que da 48 visitas de capa. El autor calcula, para determinadas visitas, el jacobiano medio J_v = E[d residual final / d h_v] sobre posiciones fuente mayores o iguales que 16 de 20 fragmentos de Wikipedia. El lens lee un estado oculto h en la visita v como lm_head(norm(J_v @ h)), de modo que la logit lens clasica es el caso particular en el que J es la identidad.

La relevancia es acotada pero clara: es una entrada para un reto de "Looped Lens Challenge" y sirve a investigadores que quieran inspeccionar que representa el modelo base en sus pasadas 2 y 3. El repositorio tiene 0 GB, 0 descargas y 0 likes en el momento de la consulta, y no incluye pesos del modelo base, solo los tensores del lens.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Lens jacobiano sobre transformer con bucles (Inkling-2-Mini, capas 6-17 repetidas 3 veces) |
| Parametros totales | No disponible (el artefacto contiene 4 tensores de 2304 x 2304 en float16) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (tensores en float16) |
| Idiomas soportados | No disponibles |
| Licencia | MIT |
| Formato de pesos | Tensores float16 (no se especifica safetensors ni GGUF; repositorio de 0 GB) |

## Arquitectura y entrenamiento

El artefacto no entrena un modelo nuevo: calcula jacobianos medios sobre el modelo base thinkingmachines/Inkling-2-Mini, que es un transformer con bucles en el que las capas 6 a 17 se ejecutan tres veces, sumando 48 visitas de capa. Para cada visita v seleccionada, el autor estima J_v como la esperanza del jacobiano del residual final respecto al estado oculto h_v, promediado sobre posiciones fuente mayores o iguales que 16 de 20 fragmentos de Wikipedia. El lens transforma un estado oculto h en lm_head(norm(J_v @ h)), generalizando la logit lens (que corresponde a J = identidad).

Se incluyen cuatro visitas: v24 (capa 12, pasada 2), v34 (capa 10, pasada 3), v35 (capa 11, pasada 3) y v36 (capa 12, pasada 3). Cada tensor tiene dimensiones 2304 x 2304 en float16. El autor indica explicitamente que no incluye jacobianos de la pasada 1 porque en esa pasada el jacobiano no es estable entre prompts, lo que es una limitacion metodologica relevante para quien quiera replicar el analisis.

## Capacidades

- Lectura interpretativa de estados ocultos intermedios del modelo base en las visitas 24, 34, 35 y 36.
- Proyeccion de estados ocultos al espacio de logits mediante jacobianos promediados, mas fiel que la logit lens con identidad.
- Analisis especifico de las pasadas 2 y 3 del transformer con bucles; no cubre la pasada 1.
- Inspeccion de representaciones en capas 10, 11 y 12 (segun la visita).
- No genera texto por si mismo: requiere el modelo base y su lm_head para producir logits.
- No soporta tool calling, agentes ni razonamiento multi-step de forma nativa; es una herramienta de analisis.
- Capacidades multilingues no documentadas; el lens se estimo sobre fragmentos de Wikipedia sin especificar idioma.
- No incluye vision, audio ni modo thinking.

## Casos de uso

- Investigacion en interpretabilidad mecanicista: permite examinar que token predice el modelo base en capas intermedias de las pasadas 2 y 3, algo que la logit lens clasica no captura con precision en modelos con bucles.
- Diagnostico de representaciones en transformers con bucles: comparar la evolucion de la representacion entre la capa 12 de la pasada 2 (v24) y la capa 12 de la pasada 3 (v36) para estudiar si el modelo refina o repite calculos.
- Validacion de tecnicas de lens: usar los jacobianos como referencia para evaluar metodos alternativos de lectura de estados ocultos (logit lens, tuned lens) en el mismo modelo base.
- Analisis de estabilidad entre prompts: el autor documenta que la pasada 1 no es estable; este artefacto permite centrar el estudio en las pasadas donde el jacobiano si lo es.
- Reproduccion de experimentos del Looped Lens Challenge: sirve como entrada de referencia para comparar con otras propuestas del reto.
- Docencia y formacion: ilustrar como se construye un lens jacobiano y como se interpreta la diferencia entre J = identidad y J promediado en un caso real con dimensiones 2304 x 2304.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El artefacto son 4 tensores de 2304 x 2304 en float16, aproximadamente 42 MB en total; cabe en cualquier GPU consumer y en CPU.
- Para usarlo hay que cargar ademas el modelo base thinkingmachines/Inkling-2-Mini, cuyos requisitos de VRAM no estan documentados en la informacion disponible.
- GPU recomendadas para el modelo base: no disponibles.
- Despliegue: no se documentan opciones (vLLM, llama.cpp, Ollama, TGI); al ser un artefacto de analisis, lo habitual seria cargarlo con PyTorch o safetensors junto al modelo base.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Artefacto | Modelo base | Tipo | Visitas cubiertas | Licencia |
|---|---|---|---|---|
| Xodark/inkling-2-mini-jacobian-lens | Inkling-2-Mini | Lens jacobiano | 24, 34, 35, 36 | MIT |
| Logit lens clasica | Cualquiera | Lens identidad | Todas | No aplica |
| Tuned lens | Cualquiera | Lens entrenado | Todas | Segun implementacion |

No se dispone de informacion sobre otras entradas del Looped Lens Challenge ni sobre lenses jacobianos comparables para el mismo modelo base.

## Limitaciones y advertencias

- No es un modelo generativo: sin el modelo base y su lm_head no produce predicciones utiles.
- No incluye jacobianos de la pasada 1 porque el autor los considera inestables entre prompts; el analisis queda restringido a las pasadas 2 y 3.
- Solo cubre cuatro visitas (24, 34, 35, 36) de las 48 posibles; no es una cobertura completa del modelo.
- Los jacobianos se promedian sobre 20 fragmentos de Wikipedia y posiciones fuente mayores o iguales que 16, lo que puede introducir sesgo de dominio y de longitud.
- No hay datos publicados de sesgos, alucinacion ni rendimiento; el riesgo principal es metodologico (interpretaciones erroneas si se usa fuera del rango de posiciones o dominios de estimacion).
- La licencia MIT permite uso comercial del artefacto, pero el modelo base tiene su propia licencia, no documentada aqui.
- Repositorio con 0 descargas y 0 likes: sin validacion comunitaria conocida.

## Enlaces

- https://huggingface.co/Xodark/inkling-2-mini-jacobian-lens
- https://huggingface.co/thinkingmachines/Inkling-2-Mini (modelo base)
