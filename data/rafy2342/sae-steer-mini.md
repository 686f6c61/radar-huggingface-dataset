# rafy2342/sae-steer-mini

## Resumen

`sae-steer-mini` es un repositorio educativo y de depuración publicado por el usuario rafy2342 en Hugging Face, no un modelo de lenguaje entrenado. Implementa una miniatura auditable de la mecánica de *activation steering*: genera activaciones sintéticas condicionadas por clase, entrena una sonda lineal y aplica un vector de direccionamiento (diferencia de medias entre clases) barriendo distintas intensidades mientras se mide la precisión de la sonda. El código es Python puro de biblioteca estándar, sin dependencias externas, y todos los números del directorio `results/` se generan ejecutando `steer.py`.

El proyecto está motivado por el trabajo SAE-StatSteer (arXiv:2607.19364), que aplica steering condicionado por calidad estadística con autoencoders dispersos sobre LLM reales. Sin embargo, el autor declara explícitamente que no reproduce esos resultados: aísla la geometría del vector de steering sobre activaciones sintéticas para inspeccionar sus modos de fallo a valores altos de alpha en pocas decenas de líneas de código. Su relevancia es práctica para investigadores que quieren entender la mecánica antes de tocar activaciones reales.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No aplica: script de mecánica de activation steering sobre activaciones sintéticas (sin red neuronal entrenada) |
| Parametros totales | No disponible (no es un modelo con pesos) |
| Parametros activos | No aplica |
| Longitud de contexto | No aplica |
| Tipos de cuantizacion | No aplica |
| Idiomas soportados | No disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | No aplica (código Python y datos sintéticos generados por `steer.py`; salidas en JSON y CSV) |

## Arquitectura y entrenamiento

No hay arquitectura de red neuronal ni entrenamiento en el sentido habitual. El repositorio implementa un pipeline mínimo: generación de activaciones sintéticas condicionadas por clase, ajuste de una sonda lineal para clasificarlas y construcción de un vector de steering como diferencia de medias entre clases. Después se barre la intensidad del vector (alpha) y se registra la precisión de la sonda en cada valor, lo que permite observar la geometría del espacio de activaciones y los fallos que aparecen cuando alpha es demasiado grande.

El código usa únicamente la biblioteca estándar de Python y se ejecuta con `python3 steer.py`, que escribe `results/sweep.json` y `sweep.csv`. El autor indica que todos los números de `results/` se generan ejecutando el script y nunca se introducen a mano. No se documentan datos de entrenamiento, número de tokens, RLHF, DPO ni innovaciones como decodificación especulativa, porque el proyecto no entrena ningún modelo.

## Capacidades

- Generación de activaciones sintéticas condicionadas por clase para experimentos de interpretabilidad.
- Entrenamiento de una sonda lineal sobre esas activaciones.
- Cálculo de un vector de steering como diferencia de medias entre clases.
- Barrido de intensidades (alpha) con seguimiento de la precisión de la sonda en cada valor.
- Registro reproducible de resultados en JSON y CSV.
- Ejecución sin dependencias externas (solo biblioteca estándar de Python).
- No soporta generación de texto, razonamiento, código, matemáticas, visión, tool calling, agentes ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Docencia de interpretabilidad: usar el script para explicar en clase cómo funciona un vector de steering y cómo se mide su efecto sobre una sonda lineal, sin necesidad de GPU ni de descargar un LLM.
- Depuración previa a implementar SAE reales: validar la lógica de barrido de alpha y el cálculo de precisión de la sonda antes de trasladar el pipeline a activaciones de un modelo real.
- Estudio de modos de fallo: inspeccionar cómo la precisión de la sonda se degrada a valores altos de alpha y usar esos datos para fijar rangos seguros en experimentos posteriores.
- Base de pruebas unitarias: integrar `steer.py` en una suite de CI para comprobar que los cambios en una implementación mayor de SAE o steering no alteran la geometría esperada en el caso sintético.
- Reproducibilidad de experimentos: regenerar `results/sweep.json` y `sweep.csv` en cualquier máquina con Python para verificar que los números publicados coinciden con los generados.
- Prototipado rápido de métricas: modificar el script para añadir nuevas métricas de evaluación (por ejemplo, distancia coseno entre vectores) y comparar su comportamiento en el caso sintético antes de aplicarlas a modelos reales.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. El repositorio solo incluye los resultados del barrido de alpha generados por `steer.py` en `results/sweep.json` y `sweep.csv`, sin cifras concretas en la model card.

## Requisitos de hardware

- VRAM: no aplica; el script no usa GPU ni carga pesos.
- GPU recomendadas: ninguna; se ejecuta en CPU con Python estándar.
- Cabe en cualquier equipo con Python 3 instalado, incluidos portátiles modestos y contenedores ligeros.
- Opciones de despliegue: ejecución directa con `python3 steer.py`; no requiere vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles; al operar sobre activaciones sintéticas de pequeño tamaño, la ejecución es de segundos, pero no se documentan cifras.

## Comparativa con modelos similares

| Proyecto | Tipo | Parametros | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| sae-steer-mini | Script de steering sintético | No aplica | No aplica | Apache-2.0 | Hugging Face (rafy2342/sae-steer-mini) |
| SAE-StatSteer (arXiv:2607.19364) | Método de steering con SAE sobre LLM reales | No disponible | No disponible | No disponible | Paper en arXiv |
| Implementaciones de SAE en LLM (p. ej. SAELens) | Librería de entrenamiento de SAE | No aplica | No aplica | No disponible | Repositorios públicos |

La comparativa es cualitativa porque `sae-steer-mini` no es un modelo con parámetros ni contexto; su función es aislar la mecánica de steering en un caso sintético, mientras que SAE-StatSteer y las librerías de SAE operan sobre activaciones de LLM reales.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no responde preguntas y no tiene pesos entrenados.
- Los resultados se obtienen sobre activaciones sintéticas, por lo que no son transferibles directamente a LLM reales ni constituyen afirmaciones de fidelidad (*faithfulness*).
- El autor excluye explícitamente del alcance el entrenamiento de SAE reales, el uso de activaciones de LLM reales y cualquier reclamación de fidelidad.
- No reproduce los números de SAE-StatSteer; quien necesite resultados sobre modelos reales debe consultar el paper original.
- No se documentan sesgos, riesgos de alucinación ni limitaciones de idioma porque el proyecto no produce texto.
- La licencia Apache-2.0 cubre el código y los datos sintéticos generados por el script; no hay restricciones comerciales conocidas, pero tampoco garantías de idoneidad para producción.
- El repositorio tiene 0 descargas y 0 likes en el momento de la consulta, sin evidencia de uso comunitario ni mantenimiento.

## Enlaces

- Hugging Face: https://huggingface.co/rafy2342/sae-steer-mini
- Paper de referencia SAE-StatSteer: https://arxiv.org/abs/2607.19364
