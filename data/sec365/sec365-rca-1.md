# Sec365/sec365-rca-1

## Resumen

Sec365 RCA-1 es un modelo de lenguaje de tipo Mixture-of-Experts (MoE) de 128 millones de parámetros (33,8 millones activos por token) entrenado desde cero en PyTorch puro por el equipo Sec365. Su proposito no es la generacion de texto general, sino actuar como la politica de un agente ReAct especializado en diagnosticar la causa raiz de tormentas de alarmas en una red 5G simulada, identificando tanto la clase de fallo (10 categorias) como el elemento de red responsable.

El modelo emplea una arquitectura decoder-only con 18 capas (8 densas y 10 MoE), 14 expertos con enrutamiento top-2, GQA, RoPE y SwiGLU, con una ventana de contexto de 3.072 tokens. Se entreno mediante ajuste supervisado sobre 2.000 episodios generados por un profesor scriptado con acceso privilegiado a las evidencias del simulador, partiendo de una inicializacion aleatoria de 53M de parametros que crecio hasta los 128M finales.

Su relevancia radica en que demuestra que un modelo pequeno entrenado desde cero puede igualar a un profesor basado en reglas en la clasificacion de la clase de fallo (FLA@1 de 0,970 en los 100 escenarios de test no usados para seleccion de checkpoint), todo ello entrenado en una unica RTX 3060 de 12 GB. Es un caso de estudio de agentes ReAct con tool calling en un dominio vertical muy acotado como es la operacion de redes 5G.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Decoder-only MoE: 18 capas (8 densas + 10 MoE), 14 expertos top-2, GQA + RoPE, SwiGLU |
| Parametros totales | 128.168.192 |
| Parametros activos | 33,8 millones por token |
| Longitud de contexto | 3.072 tokens |
| Tipos de cuantizacion | no disponible |
| Idiomas soportados | Ingles (en) |
| Licencia | Apache-2.0 (segun model card; los metadatos del Hub indican cc-by-nc-4.0, existe discrepancia) |
| Formato de pesos | safetensors (libreria pytorch) |

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only con mezcla de expertos: 18 capas en total, de las cuales 8 son densas y 10 son capas MoE con 14 expertos y enrutamiento top-2. Incorpora Grouped Query Attention (GQA) con RoPE y activacion SwiGLU. El tokenizer es propio, entrenado por el autor, sin dependencia de modelos base de terceros.

El entrenamiento se realizo desde cero con una estrategia de crecimiento progresivo: arranco con 53M de parametros desde inicializacion aleatoria, ajustado en 500 episodios de un profesor scriptado; despues crecio a 93M y finalmente a 128M copiando bloques y expertos con ruido pequeno en expertos y routers nuevos. La fase final consistio en tres epocas sobre 2.000 episodios (4,4 millones de tokens, 1 millon supervisados), con la perdida calculada unicamente sobre los segmentos `Thought:` y `Action:`. El profesor es un conjunto de reglas con acceso directo a las evidencias del simulador, mientras que el modelo solo ve las observaciones devueltas por las herramientas. Todo el entrenamiento se ejecuto en una RTX 3060 de 12 GB.

Los datos de entrenamiento son 100% sinteticos, generados por el simulador 5G SA del propio proyecto (6 sitios). Las 10 clases de fallo son: `fiber_cut`, `handover_failure`, `ue_drop_coverage`, `ric_xapp_conflict`, `amf_overload`, `cell_misconfig`, `clock_sync_loss`, `du_crash_loop`, `slice_misconfig` y `external_interference`.

## Capacidades

- Generacion de texto estructurado en el formato ReAct: escribe una linea `Thought:` seguida de una accion en JSON.
- Tool calling / function calling con cinco herramientas: `query_alarms`, `get_KPI`, `check_topology`, `lookup_3gpp_spec` y `final_answer`.
- Razonamiento multi-paso para agentes: encadena observaciones de herramientas hasta emitir una respuesta final con hasta 3 hipotesis ranqueadas, incluyendo clase de fallo, elemento de red, categoria y confianza.
- Clasificacion de causa raiz sobre 10 clases de fallo en redes 5G simuladas.
- Capacidad de consultar resumenes de especificaciones 3GPP/O-RAN mediante la herramienta `lookup_3gpp_spec`.
- Soporte multilingue limitado al ingles (segun metadatos del Hub).
- No dispone de vision, audio ni modo de razonamiento extendido con etiquetas think.

## Casos de uso

- Diagnostico automatizado de tormentas de alarmas en simuladores 5G: el modelo actua como politica de un agente ReAct que consulta alarmas, KPIs y topologia para emitir una hipotesis de causa raiz con hasta 3 candidatas. Es adecuado porque su entrenamiento replica exactamente este protocolo y el entorno de herramientas.
- Investigacion en agentes ReAct de dominio vertical: sirve como referencia reproducible para estudiar como un modelo de 128M entrenado desde cero puede aprender un protocolo de tool calling complejo (4,4 turnos de media por episodio) sin depender de un LLM base.
- Generacion de datos sinteticos de entrenamiento para RCA: el modelo y su profesor scriptado pueden usarse para producir trazas etiquetadas en el simulador, utiles para entrenar o evaluar otros agentes de operacion de red.
- Validacion de pipelines de operaciones de red (O&M) en entornos de laboratorio: permite probar flujos de diagnostico sobre las 10 clases de fallo (corte de fibra, sobrecarga de AMF, perdida de sincronizacion, etc.) antes de trasladar logica a sistemas reales.
- Educacion y formacion en operacion de redes 5G: el modelo puede ilustrar el proceso de diagnostico paso a paso (consultar alarmas, comprobar KPIs, revisar topologia) en escenarios simulados con resultados reproducibles.
- Benchmark de agentes en telecomunicaciones: los 200 escenarios de test (20 por clase) y las metricas FLA@1, FLA@3 y clase+elemento proporcionan un banco de pruebas concreto para comparar politicas de agente en este dominio.
- Analisis de conflictos RIC/xApp y errores de configuracion de slices: el modelo cubre clases de fallo especificas (`ric_xapp_conflict`, `slice_misconfig`) que en redes reales son dificiles de reproducir, por lo que el simulador y el agente permiten estudiarlas de forma controlada.

## Benchmarks y rendimiento

| Conjunto | FLA@1 | FLA@3 | Clase + elemento |
|---|---|---|---|
| Escenarios 100–199 (n = 100), nunca usados en seleccion de checkpoint | 0,970 ± 0,033 | 0,990 | 0,770 ± 0,082 |
| Todos los 200 escenarios | 0,955 ± 0,029 | 0,965 | 0,740 ± 0,061 |
| Profesor scriptado (reglas con acceso privilegiado), 200 escenarios | 0,960 ± 0,027 | 0,975 | 0,880 ± 0,045 |
| Qwen2.5-3B-Instruct como agente sin ajuste (escenarios 0–39) | 0,000 | 0,000 | 0,000 |

Los intervalos ± son intervalos binomiales de 95%. Los escenarios 0–39 se usaron para seleccionar el checkpoint, por lo que la cifra limpia es la de los escenarios 100–199. El modelo empata con el profesor en la clase de fallo y queda 14 puntos por detras en la identificacion del elemento exacto, principalmente en fallos de celula donde celulas vecinas del mismo sitio se confunden.

Acertos por clase en los 200 escenarios (clase correcta / clase y elemento correctos, de 20 por clase):

| Fallo | RCA-1 | Profesor |
|---|---|---|
| `slice_misconfig` | 20 / 20 | 20 / 20 |
| `du_crash_loop` | 19 / 19 | 20 / no disponible |

El resto de clases no aparece en la informacion disponible. La comparacion con Qwen2.5-3B-Instruct (quantizado en 4 bits y sin ajuste al protocolo) muestra 0,000 en las tres metricas porque ninguno de los 40 episodios llego a `final_answer`; esto indica que el protocolo no es trivial, no que RCA-1 sea superior a un LLM ajustado.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; con 128M de parametros en safetensors el modelo ocupa aproximadamente 0,5 GB en el repositorio, por lo que en fp32 rondaria los 0,5 GB y en fp16 unos 0,25 GB de pesos.
- GPU recomendadas: el autor entreno en una RTX 3060 de 12 GB; por tamano cabe en cualquier GPU consumer moderna (RTX 3060, RTX 4090, etc.).
- Cabe en GPU consumer: si, incluida una RTX 3060 de 12 GB.
- Opciones de despliegue: el repositorio usa PyTorch, tokenizers, safetensors y networkx; no se mencionan vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: cada episodio (4,4 turnos de media) tarda aproximadamente 30 s tanto en una RTX 3060 como en una CPU i5-10400F.
- Reproducibilidad: ejecutar el repositorio en los escenarios 100–199 en la misma GPU (RTX 3060, semilla 42) reproduce las 100 trayectorias byte a byte; la decodificacion es muestreada con temperatura 0,3, por lo que en otra GPU o en CPU las trayectorias cambian aunque la estadistica no deberia cambiar.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Sec365 RCA-1 | 128M totales / 33,8M activos | 3.072 tokens | FLA@1 0,970 en escenarios 100–199 | Apache-2.0 (model card) / cc-by-nc-4.0 (metadatos Hub) | Hugging Face |
| Qwen2.5-3B-Instruct (sin ajuste al protocolo) | 3.000M | no disponible | 0,000 en FLA@1, FLA@3 y clase+elemento (escenarios 0–39) | no disponible | Hugging Face |
| Profesor scriptado (referencia, no es un LM) | no aplica | no aplica | FLA@1 0,960, clase+elemento 0,880 en 200 escenarios | no disponible | interno del proyecto |

No se dispone de informacion sobre otros modelos comparables en la misma categoria (agentes RCA para telecomunicaciones).

## Limitaciones y advertencias

- Dominio extremadamente acotado: el modelo solo funciona dentro de su propio simulador y andamiaje ReAct, y no transfiere a datos de red reales.
- Datos 100% sinteticos: el rendimiento en escenarios reales o en simuladores distintos no esta validado.
- Riesgo de confusion en la identificacion del elemento: la precision clase+elemento es de 0,770 frente a 0,880 del profesor, con confusiones entre celulas vecinas del mismo sitio.
- Idioma: solo soporta ingles segun los metadatos del Hub.
- Discrepancia de licencia: la model card indica Apache-2.0, pero los metadatos del Hub indican cc-by-nc-4.0 (no comercial). Antes de un uso comercial debe aclararse cual prevalece.
- Decodificacion muestreada (temperatura 0,3): las trayectorias no son deterministas entre GPUs o en CPU, aunque las estadisticas agregadas deberian mantenerse.
- Dependencia de herramientas externas: el modelo asume la disponibilidad de `query_alarms`, `get_KPI`, `check_topology`, `lookup_3gpp_spec` y `final_answer` con el formato exacto del simulador.
- No es un modelo de proposito general: no debe usarse para generacion de texto, codigo o conversacion fuera de su protocolo ReAct.
- Sin datos publicados sobre sesgos, alucinacion fuera de dominio ni comportamiento con prompts adversariales.
- El modelo no ha sido comparado con un LLM ajustado al mismo protocolo, por lo que la ventaja frente a alternativas ajustadas no esta establecida.

## Enlaces

- Hugging Face: https://huggingface.co/Sec365/sec365-rca-1
- DOI: https://doi.org/10.57967/hf/12691
- No se han encontrado otros enlaces (paper, blog, repositorio o demo) en la informacion proporcionada.
