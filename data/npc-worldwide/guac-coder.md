# npc-worldwide/guac-coder

## Resumen

guac-coder es un adaptador de aprendizaje por refuerzo (GRPO) desarrollado por npc-worldwide orientado a la generacion de codigo Python para investigacion cientifica. No se trata de un modelo base con pesos publicados, sino de un conjunto de herramientas de entrenamiento y evaluacion que ensena a un modelo existente (por ejemplo, Qwen/Qwen2.5-Coder-7B) a escribir codigo que cumpla un conjunto opinado de convenciones de codigo de investigacion, codificadas como 13 reglas de recompensa basadas en reglas que se puntuan en el intervalo [-1, 1].

El sistema se distribuye como paquete Python instalable (`pip install -e .`) con extras para Apple Silicon (mlx) y CUDA/CPU (torch). Incluye un adaptador de recompensa (GuacRewardAdapter), utilidades de entrenamiento GRPO (guac-train), evaluacion (guac-eval), puntuacion de fragmentos (guac-reward), generacion de trazas desde modelos locales de Ollama (guac-coder trace) y una herramienta de auditoria (guac-audit) para medir el acuerdo entre distintos evaluadores de recompensa.

Su relevancia actual radica en que aborda un problema poco tratado: alinear modelos de codigo con convenciones estilisticas y de ingenieria especificas de un dominio (codigo cientifico reproducible, con checkpoints, escritura incremental, logging en lugar de print, sin clases innecesarias ni try/except), mediante recompensas verificables y auditables, en lugar de depender unicamente de juicios generativos de LLM. La licencia es MIT.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | No disponible (adaptador GRPO sobre modelos base externos; no se publican pesos de un modelo propio) |
| Parametros totales | No disponible (depende del modelo base elegido, p. ej. Qwen2.5-Coder-7B) |
| Parametros activos | No disponible |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible (el modelo base puede cuantizarse segun su propio soporte) |
| Idiomas soportados | No disponible |
| Licencia | MIT |
| Formato de pesos | No disponible (el repositorio contiene codigo Python, no pesos; los pesos resultantes del entrenamiento dependen del modelo base) |

## Arquitectura y entrenamiento

guac-coder no define una arquitectura de red neuronal propia: es un marco de entrenamiento y evaluacion que aplica GRPO (Group Relative Policy Optimization) sobre un modelo base de codigo (el ejemplo de la model card usa Qwen/Qwen2.5-Coder-7B). La innovacion principal reside en el diseno de la funcion de recompensa: 13 reglas implementadas en `guac_coder/grpo_rewards.py`, cada una devolviendo un escalar en [-1, 1], que se agregan mediante la media no ponderada (`combined_grpo_reward`) para formar la recompensa escalar del entrenamiento.

Las 13 reglas cubren preferencias de estilo y estructura: preferir `chroptiks` para graficos, penalizar `seaborn` (con -1.0 descalificante), penalizar rejillas de graficos, titulos de graficos y graficos de barras/circular; preferir `pd.DataFrame.to_csv` sobre `csv.DictWriter`; penalizar comentarios narrativos, `try/except` y clases innecesarias; premiar `logging` sobre `print`; exigir escrituras incrementales, soporte de checkpoint/reanudacion y estructura de funciones con guarda `__main__`. El sistema admite tres evaluadores: `static` (regex + inspeccion AST, por defecto), `decision` (modelo de decision local via Ollama `/v1/systemone`, con 17 preguntas tipadas si/no y probabilidad calibrada) y `llm` (LLM generativo como juez que devuelve JSON). La herramienta `guac-audit` mide el acuerdo entre evaluadores y detecta huecos peligrosos (`static>0, decision<0`) donde la recompensa estatica premia codigo que otro evaluador considera violacion.

## Capacidades

- Entrenamiento GRPO sobre modelos de codigo con recompensas verificables basadas en reglas.
- Puntuacion de fragmentos de codigo Python con 13 reglas de recompensa en [-1, 1].
- Tres modos de evaluacion intercambiables: estatico (regex/AST), modelo de decision local y LLM generativo como juez.
- Generacion de trazas puntuadas desde modelos locales de Ollama (`guac-coder trace`).
- Auditoria de cambios en recompensas con informes de acuerdo por regla y deteccion de huecos.
- Integracion como adaptador de recompensa en Python (`GuacRewardAdapter`) y via CLI.
- Soporte de entrenamiento en Apple Silicon (mlx) y CUDA/CPU (torch).
- No se documentan capacidades de vision, audio, tool calling ni agentes en el modelo base; dependen del modelo sobre el que se aplique.

## Casos de uso

- Estandarizacion de codigo cientifico: aplicar guac-coder para entrenar o puntuar modelos que generen scripts de analisis de datos con escritura incremental y checkpoints, reduciendo la perdida de resultados en ejecuciones largas.
- Revision automatizada de estilo en repositorios de investigacion: usar `guac-reward` en CI para puntuar pull requests segun las 13 reglas y bloquear violaciones descalificantes como el uso de `seaborn`.
- Construccion de pipelines de RL para codigo: emplear `guac-train` con GRPO sobre Qwen2.5-Coder-7B para adaptar un modelo a las convenciones del equipo sin necesidad de un dataset de preferencias humano.
- Auditoria de funciones de recompensa: usar `guac-audit` para comparar evaluadores estaticos y de decision y detectar reglas que premian codigo incorrecto antes de desplegarlas en entrenamiento.
- Generacion de datos de entrenamiento: `guac-coder trace` produce trazas puntuadas desde modelos Ollama locales, utiles para construir corpus etiquetados de codigo conforme a convenciones.
- Evaluacion comparativa de modelos de codigo: puntuar la salida de distintos modelos locales con las mismas 13 reglas para seleccionar el que mejor respeta las convenciones del dominio.
- Investigacion en alineacion: estudiar el efecto de recompensas basadas en reglas frente a jueces generativos en la calidad del codigo producido.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible. La model card solo reporta metricas de acuerdo del evaluador sobre un corpus etiquetado: el evaluador `static` obtiene 1.00 frente a las etiquetas y `tev1:0.8b` obtiene 0.80, con casos de violaciones falsas claras. No se aportan resultados de MMLU, HumanEval, GSM8K ni similares.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible para un modelo propio; depende del modelo base. Para Qwen2.5-Coder-7B en FP16 se requieren aproximadamente 14-16 GB de VRAM, y en cuantizacion de 4 bits alrededor de 4-5 GB.
- GPU recomendadas: no especificadas. El entrenamiento GRPO con torch requiere CUDA; con mlx requiere Apple Silicon. Para el modelo base de 7B se recomienda A100, H100 o RTX 4090.
- Cabe en GPU de consumo: si, con el modelo base cuantizado (por ejemplo, RTX 3090/4090 con 24 GB para FP16 de 7B o GPUs de 8 GB con cuantizacion 4 bits).
- Opciones de despliegue: Ollama (usado por el evaluador `decision` y por `guac-coder trace`), mlx para Apple Silicon, torch para CUDA/CPU. No se mencionan vLLM, llama.cpp ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

| Aspecto | guac-coder | Qwen2.5-Coder-7B (base) | Adaptadores GRPO genericos |
|---|---|---|---|
| Tipo | Marco GRPO + recompensas | Modelo de codigo | Entrenamiento RL |
| Parametros | Depende del base | 7B | Depende del base |
| Contexto | No disponible | No disponible en esta ficha | No disponible |
| Recompensas | 13 reglas auditables | No aplica | Generativas o basadas en tests |
| Licencia | MIT | No disponible en esta ficha | Variable |
| Disponibilidad | Codigo en Hugging Face | Pesos publicos | Variable |

No se dispone de datos de rendimiento comparativo entre estas alternativas en la informacion proporcionada.

## Limitaciones y advertencias

- No se publican pesos de modelo; el repositorio es codigo de entrenamiento y evaluacion, por lo que no puede usarse directamente como modelo de inferencia sin entrenar sobre un base.
- La recompensa premia la ausencia de violaciones: un fragmento que no hace nada obtiene credito positivo (`x = 1` puntua +0.077), por lo que solo son significativos los rankings dentro de un grupo GRPO, no los valores absolutos.
- El evaluador estatico puede tener huecos que premian codigo incorrecto; la model card advierte explicitamente del riesgo de pagar al modelo por escribir mal codigo (`static>0, decision<0`).
- El evaluador de decision local (`tev1:0.8b`) alcanza solo 0.80 de acuerdo con las etiquetas y produce violaciones falsas, por lo que no debe usarse como oraculo.
- No se documentan sesgos, idiomas soportados ni comportamiento multilingue.
- Licencia MIT permite uso comercial del codigo, pero las obligaciones del modelo base subyacente deben respetarse por separado.
- No hay datos de benchmarks, latencia ni throughput que permitan estimar calidad en produccion.

## Enlaces

- Hugging Face: https://huggingface.co/npc-worldwide/guac-coder
