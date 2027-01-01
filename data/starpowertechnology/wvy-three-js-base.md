# StarpowerTechnology/WVY-Three.js-Base

## Resumen

WVY-Three.js-Base es un modelo de lenguaje GPT de tipo decoder-only, preentrenado desde cero por StarpowerTechnology sobre la documentacion oficial completa de Three.js (referencia de API y manual en ingles, version r188). Con 13,89 millones de parametros y un contexto de solo 256 tokens, es un modelo base diminuto cuyo objetivo declarado es continuar texto siguiendo el estilo de la documentacion de Three.js y el codigo JavaScript asociado, no seguir instrucciones.

Su relevancia es experimental y educativa: demuestra el flujo completo de preentrenamiento desde cero (tokenizador BPE byte-level de 8.192 entradas entrenado sobre el propio corpus, entrenamiento de 6.000 pasos en un Apple M4 con MPS en unos 97 minutos) sobre un corpus muy pequeno de 879 paginas y 745.178 tokens de entrenamiento. Distribuido bajo licencia MIT en formato safetensors y PyTorch, esta pensado para investigacion y pruebas, no para produccion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | GPT decoder-only (pre-LayerNorm, activacion GELU, embeddings compartidos) |
| Parametros totales | 13.891.584 (13,89 M) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | 256 tokens |
| Tipos de cuantizacion | no disponible (pesos publicados en safetensors; cuantizaciones GGUF/otros no publicadas) |
| Idiomas soportados | ingles (en) |
| Licencia | MIT |
| Formato de pesos | safetensors (libreria PyTorch) |

Otros datos de arquitectura: 6 capas, 6 cabezas de atencion, anchura de 384, dropout 0.2, tokenizador byte-level BPE con vocabulario de 8.192 entradas. Tamano del repositorio en el Hub: 0,1 GB.

## Arquitectura y entrenamiento

El modelo es un transformer decoder-only de estilo GPT con pre-LayerNorm, GELU y embeddings compartidos entre entrada y salida, configurado con 6 capas, 6 cabezas y dimension oculta de 384. El tokenizador es un byte-level BPE de 8.192 tokens entrenado sobre el propio corpus.

El corpus de entrenamiento son las 879 paginas (819 de referencia de API y 60 de manual) de la documentacion oficial de Three.js r188 (0.188.0), con 2,9 millones de caracteres que se dividen en 745.178 tokens de entrenamiento y 32.011 de validacion (particion 95/5 por pagina). El entrenamiento uso AdamW con learning rate 1e-3, decaimiento coseno hasta 1e-4, 200 pasos de warmup, weight decay 0,1, batch de 32 x 256 y 6.000 pasos en un Apple M4 (MPS). Los pesos publicados corresponden al mejor checkpoint de validacion, en el paso 1.500, con val loss 2.961 (train loss 1.116); los pasos posteriores sobreajustan (paso 6.000: train 0.113, val 3.847). No hay datos sobre RLHF, DPO u otras tecnicas de alineacion.

## Capacidades

- Continuacion de texto en estilo de documentacion tecnica y codigo JavaScript/Three.js (por ejemplo, a partir de "const scene = new THREE.").
- Reproduccion de estilo de documentacion y de nombres reales de la API de Three.js a partir del corpus de r188.
- Generacion de fragmentos cortos de codigo Three.js y WebGL, sin garantia de correccion sintactica ni funcional.
- Unico idioma: ingles.
- No soporta instrucciones (es un modelo base, no instruct): la interfaz natural es la continuacion de texto.
- No hay soporte documentado de tool calling, function calling, agentes, razonamiento multi-paso, modo thinking, vision ni audio.

## Casos de uso

- Autocompletado de ejemplos de Three.js en un editor local: dado un prefijo como el inicio de una escena o de una llamada a la API, el modelo continua con construcciones y nombres de API frecuentes en r188, util como sugerencia experimental con revision humana.
- Prototipos educativos de entrenamiento de LLM: el repositorio y la model card documentan corpus, tokenizador, hiperparametros y curva de validacion, lo que lo convierte en una referencia reproducible para mostrar sobreajuste con corpus pequenos.
- Generacion de ejemplos sinteticos de documentacion de Three.js para pruebas internas de parsers o validadores de codigo, aceptando un filtrado posterior.
- Estudio de tokenizacion y modelado de lenguaje en dominios muy especializados: el modelo demuestra el comportamiento de un byte-level BPE de 8.192 tokens entrenado sobre 745.178 tokens de un unico dominio tecnico.
- Benchmark docente de sobreajuste: con checkpoints intermedios documentados (paso 1.500 frente a paso 6.000), sirve para ilustrar la diferencia train/val loss en modelos pequenos y corpus reducidos.
- Exploracion de pipelines de continuacion de texto con ventana de 256 tokens en entornos con recursos minimos (inferencia en CPU o un Apple M4), como validacion previa de despliegues mas grandes.
- Generacion de fragmentos de codigo en la interfaz de navegador del autor (pagina de prueba local en http://localhost:7860 mediante chat.py), util como demo de integracion local.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la informacion disponible.

Los unicos datos de calidad reportados son las perdidas de entrenamiento y validacion del autor: val loss 2.961 y train loss 1.116 en el checkpoint publicado (paso 1.500), y val loss 3.847 y train loss 0.113 en el paso 6.000, con sobreajuste declarado despues del paso 1.500.

## Requisitos de hardware

- Inferencia en precision completa (fp32) de 13,89 M parametros: aproximadamente 56 MB de pesos, mas activaciones y KV cache muy pequenos; cabe en cualquier CPU y GPU actual, y en telefono o microcomputadora.
- Con cuantizacion (aunque no se publican pesos cuantizados), el modelo quedaria en el rango de decenas de MB, pero no hay ficheros GGUF disponibles en el repositorio.
- GPU recomendadas: no necesita GPU dedicada; fue entrenado en un Apple M4 mediante MPS y puede ejecutarse en RTX 4090, A100 o H100 sin aprovecharlas.
- Cabe en cualquier GPU de consumo (incluso integradas) y en Raspberry Pi con PyTorch en CPU.
- Despliegue: el autor proporciona load.py (dependencias torch, numpy, safetensors) y chat.py con pagina de prueba local en http://localhost:7860. No hay documentacion sobre vLLM, TGI, Ollama o llama.cpp para este modelo.
- Latencia y throughput no disponibles en la informacion proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Idioma | Licencia | Disponibilidad | Notas |
|---|---|---|---|---|---|---|
| WVY-Three.js-Base | 13,89 M | 256 | ingles | MIT | Hub, safetensors | Modelo base de dominio Three.js, sin benchmarks publicados |
| Modelo comparable 1 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |
| Modelo comparable 2 | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible en la informacion proporcionada |

No se dispone de datos de modelos comparables en la informacion proporcionada para elaborar una comparativa rigurosa frente a alternativas de la misma categoria.

## Limitaciones y advertencias

- Modelo muy pequeno (13,89 M) entrenado sobre un corpus muy pequeno: la prosa extensa degenera en texto sin sentido y el codigo generado no esta garantizado como correcto o ejecutable.
- Ventana de contexto de solo 256 tokens, insuficiente para archivos, conversaciones o documentacion extensa.
- Modelo base, no instruct: no sigue instrucciones ni responde preguntas; solo continua texto.
- Solo ingles; cualquier uso en castellano u otros idiomas queda fuera de su distribucion de entrenamiento.
- Sesgos y sobreajuste: el checkpoint publicado muestra una brecha alta entre train loss (1.116) y val loss (2.961), y los pasos posteriores sobreajustan gravemente.
- Riesgo de alucinacion de nombres de API y metodos de Three.js, especialmente fuera del estilo exacto de la documentacion r188.
- Licencia MIT para los pesos del modelo; la documentacion de Three.js usada como corpus es MIT (copyright three.js authors), por lo que conviene conservar las atribuciones correspondientes.
- El autor lo declara explicitamente para investigacion y diversion, no para produccion.
- Fecha de creacion en el Hub: 31 de diciembre de 2026; a fecha de esta ficha no tiene descargas ni likes registrados.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/StarpowerTechnology/WVY-Three.js-Base
- Perfil del autor: https://huggingface.co/StarpowerTechnology
- Sitio del autor: https://wvyworld.com
- Documentacion de Three.js (r188): https://threejs.org
- Ficheros citados en la model card: `train.log`, `load.py`, `chat.py` (disponibles en el repositorio del modelo en el Hub)
