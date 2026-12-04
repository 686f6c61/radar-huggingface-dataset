# Rubixx982/looped-lens-weights

## Resumen

Looped lens weights es un conjunto de pesos de interpretabilidad (tuned lens de bajo rango) para el modelo Inkling 2 Mini de Thinking Machines. No es un modelo generativo: es un artefacto auxiliar que permite leer las representaciones internas del modelo base en distintas "visitas" a una capa recurrente y proyectarlas al espacio de logits, de modo que se puede inspeccionar que "piensa" el modelo en cada iteracion del bucle. Lo publica el usuario Rubixx982 en el contexto del Looped Lens Challenge organizado por NDIF.

El artefacto contiene una correccion lineal por visita con matrices A (2304x32), B (32x2304) y un sesgo c (2304) en float32, para diez visitas concretas (22, 23, 24, 35, 36, 43, 44, 45, 46 y 47). La correccion parte de cero (equivalente al logit lens clasico) y se entrena para concentrar probabilidad en el token de respuesta de preguntas de respuesta unica.

Su relevancia es acotada pero especifica: sirve como herramienta de investigacion en interpretabilidad mecanicista de modelos con capas recurrentes o "looped", donde una misma capa se ejecuta varias veces y el estado intermedio cambia entre visitas. El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, y un tamano de 0.0 GB.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Tuned lens de bajo rango (correccion lineal por visita) sobre Inkling 2 Mini |
| Parametros totales | 10 visitas x (A [2304x32] + B [32x2304] + c [2304]); aproximadamente 1,5 M de parametros por visita, unos 15 M en total (estimacion a partir de las dimensiones indicadas) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no disponible (depende del modelo base Inkling 2 Mini) |
| Tipos de cuantizacion | no disponible; pesos en float32 |
| Idiomas soportados | no disponible |
| Licencia | MIT |
| Formato de pesos | safetensors (`lens.safetensors`) |

## Arquitectura y entrenamiento

El lens aplica, para cada visita `v` a una capa, una normalizacion RMS sobre el estado de entrada `x`, seguida de una correccion de bajo rango `z' = z + (z @ A{v}) @ B{v} + c{v}` y una proyeccion final mediante `unembed(final_norm(z'))`. Las matrices A y B tienen rango 32 sobre un espacio oculto de 2304 dimensiones, lo que constituye una correccion de baja capacidad disenada para no sobreajustar y para partir del logit lens (correccion nula). El sesgo c permite un desplazamiento por dimension.

El entrenamiento se realiza por visita, de forma independiente, con el objetivo de asignar probabilidad al token de respuesta de preguntas de respuesta unica. La model card no especifica el numero de tokens de entrenamiento, la composicion del dataset, la funcion de perdida exacta ni si se uso RLHF o DPO (no aplica a un lens). Tampoco se detalla el regimen de entrenamiento (learning rate, epochs, split de validacion). La lectura del estado se hace en el ultimo token `?` si existe, y en caso contrario en el ultimo token.

## Capacidades

- Inspeccion de representaciones internas de Inkling 2 Mini en visitas concretas a capas recurrentes (22, 23, 24, 35, 36, 43, 44, 45, 46, 47).
- Proyeccion de estados intermedios al espacio de vocabulario mediante el `unembed` del modelo base.
- Correccion de bajo rango (rango 32) sobre el logit lens clasico para mejorar la legibilidad de las predicciones intermedias.
- Soporte de lectura condicionada al ultimo token `?` en preguntas de respuesta unica.
- No soporta generacion de texto, tool calling, agentes, vision ni audio: es un artefacto de analisis, no un modelo de lenguaje.
- No se documentan capacidades multilingues propias; dependen del vocabulario y del modelo base.

## Casos de uso

- Analisis de circuitos en modelos con capas recurrentes: permite comparar la distribucion de logits en cada visita a una misma capa y detectar en que iteracion emerge la respuesta correcta.
- Diagnostico de "cuando" sabe el modelo: con preguntas de respuesta unica se puede trazar la curva de probabilidad del token correcto a lo largo de las visitas 22 a 47.
- Validacion de hipotesis de interpretabilidad: comparar el lens entrenado con el logit lens puro para medir la ganancia de la correccion de bajo rango en cada visita.
- Reproducibilidad de experimentos del Looped Lens Challenge: sirve como baseline o punto de comparacion para otros lenses presentados al reto.
- Auditoria de sesgos internos: inspeccionar que tokens alternativos reciben probabilidad en visitas tempranas frente a tardias en preguntas sensibles.
- Investigacion educativa: material para ensenar tecnicas de tuned lens y lectura de estados ocultos en cursos de interpretabilidad.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

## Requisitos de hardware

- El lens en si ocupa del orden de decenas de MB en float32 (unos 15 M de parametros estimados), por lo que cabe en cualquier GPU consumer.
- El coste real lo determina el modelo base Inkling 2 Mini, cuyos requisitos de VRAM no se detallan en la informacion proporcionada.
- GPU recomendadas: no disponible para el modelo base; para el lens, cualquier GPU con al menos unos pocos GB libres es suficiente.
- Despliegue: carga directa de `lens.safetensors` con `safetensors` o PyTorch; no aplica vLLM, llama.cpp, Ollama ni TGI, ya que no es un modelo generativo.
- Latencia y throughput: no disponibles; dependen de la extraccion de estados del modelo base.

## Comparativa con modelos similares

| Artefacto | Tipo | Rango | Visitas cubiertas | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Looped lens weights (este) | Tuned lens de bajo rango | 32 | 10 visitas | MIT | Hugging Face |
| Logit lens clasico | Proyeccion directa sin correccion | no aplica | cualquiera | no aplica | implementacion ad hoc |
| Tuned lens estandar | Afin por capa | completo | una por capa | no disponible | literatura |
| Otros envios al Looped Lens Challenge | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Solo cubre diez visitas concretas; no permite inspeccionar visitas fuera de ese conjunto.
- Entrenado para preguntas de respuesta unica; su calibracion en texto libre, codigo o conversacion no esta documentada.
- La correccion es lineal y de rango 32, por lo que puede no capturar transformaciones no lineales entre visitas.
- No se especifican datos de entrenamiento ni evaluacion, lo que impide juzgar su fidelidad fuera del conjunto de entrenamiento.
- Repositorio con 0 descargas y 0 likes: no hay evidencia de uso o validacion por terceros.
- La licencia MIT permite uso comercial del artefacto, pero el uso del modelo base Inkling 2 Mini queda sujeto a su propia licencia, no detallada aqui.
- Riesgo de interpretacion erronea: el lens aproxima la prediccion del modelo, no la explica causalmente; no debe usarse como prueba de mecanismos internos sin validacion adicional.
- No es un modelo de lenguaje: no debe desplegarse en produccion como generador.

## Enlaces

- Hugging Face: https://huggingface.co/Rubixx982/looped-lens-weights
- Modelo base Inkling 2 Mini: https://huggingface.co/thinkingmachines/Inkling-2-Mini
- Looped Lens Challenge (NDIF): https://ndif.us/looped-lens-challenge/
