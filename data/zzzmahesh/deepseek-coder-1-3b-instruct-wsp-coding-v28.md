# zzzmahesh/deepseek-coder-1.3b-instruct-WSP-Coding-v28

## Resumen

DeepSeek Coder 1.3B Instruct WSP Coding v28 es una edicion experimental de pesos del modelo DeepSeek Coder 1.3B Instruct, publicada por el usuario zzzmahesh en Hugging Face. No es un entrenamiento nuevo ni un fine-tuning clasico: se trata de una modificacion quirurgica de un unico tensor mediante tecnicas de programacion en espacio de pesos (weight-space programming) y edicion de modelos, orientada a mejorar tareas acotadas de reparacion de codigo en Python y Java.

El modelo base, desarrollado por DeepSeek AI, es un transformer decoder-only de 1.346.471.936 parametros (1,3B) especializado en codigo y con variante instruct. La edicion sustituye el tensor `model.layers.23.mlp.down_proj.weight` con una correccion supervisada obtenida sin gradientes, que cambia un 0,897% de la matriz original y mejora el flujo controlado de codigo en dos archivos de 2/16 a 5/16 proyectos correctos en un estudio pequeno.

Su relevancia es metodologica mas que practica: sirve como caso reproducible de edicion de pesos que altera un comportamiento concreto sin reentrenar el modelo, con hashes verificables, traces de evaluacion y codigo de aplicacion incluido. No debe interpretarse como una mejora general de capacidades de programacion ni de comportamiento agente.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con MLP por capa (solo se edita la capa 23, proyeccion `down_proj`) |
| Parametros totales | 1.346.471.936 (~1,3B) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible en la informacion proporcionada (heredada del modelo base DeepSeek Coder 1.3B) |
| Tipos de cuantizacion | no disponibles en el repositorio; el checkpoint se publica en safetensors y se ha ejecutado en BF16 |
| Idiomas soportados | no disponibles en los metadatos; la evaluacion cubre Python y Java |
| Licencia | DeepSeek License Agreement (`other`, `license_name: deepseek`); aplican parrafo 5 y restricciones de uso del Anexo A |
| Formato de pesos | safetensors (checkpoint completo de 2,7 GB + `wsp/replacement.safetensors` con el tensor modificado) |

## Arquitectura y entrenamiento

La arquitectura es la del DeepSeek Coder 1.3B Instruct original: un transformer generativo tipo LLaMA con atencion causal y MLP por bloque. Sobre ese modelo, el autor aplica una correccion supervisada sin gradientes en una unica proyeccion residual del bloque 23 (`model.layers.23.mlp.down_proj.weight`). El ajuste se realiza con 18 operaciones en Python y Java; ocho operaciones independientes por lenguaje seleccionan entre correcciones de margen vectoriales y escalares con separaciones de 1 y 4. La configuracion elegida fue `coupled1`, que sube de 116 a 124 tokens correctos en modo teacher forcing sobre 145.

No hay, por tanto, reentrenamiento completo ni datos adicionales de pretraining o RLHF mas alla del modelo base. La magnitud del cambio relativo en la matriz es de 0,897%. Se publica un hash SHA-256 de la matriz original (`07bcab27...`) y de la modificada (`55fa375c...`), junto con el script de aplicacion que sustituye el tensor sobre el checkpoint base fijado a la revision `e063262dac8366fc1f28a4da0ff3c50ea66259ca`. Las pruebas se ejecutaron con Transformers 5.22.2, PyTorch 2.15.0, en CPU y BF16.

## Capacidades

- Generation de texto especializada en codigo, heredada del modelo base DeepSeek Coder 1.3B Instruct.
- Reparacion de codigo en un flujo controlado de dos archivos: seleccionar un archivo entre tres, generar dos expresiones de retorno y elegir un parche entre tres opciones tras un fallo visible.
- Generacion de expresiones de retorno con presupuesto de 20 tokens por expresion en el protocolo de evaluacion.
- Reparacion de proyectos reales (h11 0.16.0, FastCSV 2.2.2) con localizacion de fallos y ciclos de test/reintento acotados.
- Soporte de conversacion base (`conversational` en los tags) por procedencia del modelo instruct original.
- Capacidades de tool calling, function calling, uso de agentes o modo thinking: no disponibles o no documentadas en la informacion proporcionada.
- Capacidades de vision o audio: no disponibles.
- La mejora se limita al dominio de edicion de codigo evaluado; el propio autor advierte que no establece una mejora general de programacion ni de comportamiento agente.

## Casos de uso

- Validacion metodologica de weight-space programming: investigar si una edicion de un solo tensor de un modelo de 1,3B puede cambiar de forma medible un comportamiento acotado, reproduciendo los hashes y las trazas del repositorio.
- Reproduccion de experimentos de edicion de modelos: aplicar `wsp/replacement.safetensors` sobre la revision exacta del base mediante el script incluido y comparar resultados con el stock en los casos publicados.
- Estudio de reparacion automatica de bugs en Python y Java: usar el flujo de dos archivos y las correcciones `coupled1` como linea base experimental para experimentos de patching con presupuestos reducidos de tokens.
- Evaluacion en entornos de bajo coste: al ser un modelo de 1,3B ejecutable en CPU en BF16 en las pruebas del autor, permite ciclos rapidos de experimentacion sin GPUs de gama alta.
- Investigacion sobre sensibilidad a orden de opciones y lotes: el autor documenta variaciones en los resultados segun el orden de archivos (stock [2,3,4] frente a edit [5,4,6]), lo que lo hace util para estudiar robustez de evaluaciones.
- Linea base negativa para pipelines de agentes de codigo: en el test sin sugerencias de funcion completa, tanto stock como edit obtuvieron 0/4, lo que sirve como referencia para medir mejoras en tareas agente sin menú de soluciones.
- Comparacion de tecnicas de edicion: punto de partida para comparar ediciones sin gradientes en una sola capa frente a fine-tuning completo o LoRA en un modelo tan pequeno.

## Benchmarks y rendimiento

Resultados publicados por el autor en la model card:

| Metrica | Stock | WSP v28 |
|---|---|---|
| Python /8 | 2 | 3 |
| Java /8 | 0 | 2 |
| Full /16 | 2 | 5 |
| Sin reintentos /16 | 0 | 3 |
| Archivo suministrado /16 | 8 | 10 |
| Primeros modulos /32 | 15 | 19 |
| Cambios de control /8 | 0 | 1 |
| Reparacion FastCSV 2.2.2 | pasa | pasa |
| Reparacion h11 0.16.0 | no pasa | no pasa |
| Funciones completas sin sugerencias /4 | 0 | 0 |
| HumanEvalPack subconjunto 48 sitios | 41 | 42 |

Notas de interpretacion del propio autor: la ganancia en el camino principal fue de 4 proyectos y se perdio 1; de 5 veredictos modificados, los 5 se reprodujeron individualmente. El valor p de sign-flip emparejado sin ajustar fue 0,375, no significativo. Con tres ordenes de archivos distintos, stock obtuvo [2,3,4] y edit [5,4,6]. La mejora en HumanEvalPack (41→42) proviene de un unico caso de Python, con una diferencia descrita como fragil. No se han publicado resultados en MMLU, HumanEval estandar u otros benchmarks generales.

## Requisitos de hardware

- VRAM estimada: alrededor de 2,7 GB en BF16 para los pesos, sin contar el overhead de activaciones y contexto; en cuantizacion de 8 bits, del orden de 1,5 GB (no verificada por el autor).
- GPU recomendadas: no aplica de forma especifica; el checkpoint se ejecuto en CPU en BF16 en las pruebas publicadas.
- Cabe en GPU consumer: si, cabe en tarjetas con 4-8 GB de VRAM como RTX 3060, RTX 4050/4060 o incluso iGPU modernas con cuantizacion; cargar en BF16 requiere al menos 4 GB libres.
- Opciones de despliegue: Transformers con `AutoModelForCausalLM` y `AutoTokenizer`; los tags incluyen `text-generation-inference` y `endpoints_compatible`, por lo que teoricamente es compatible con TGI. No se han publicado conversiones GGUF ni contenedores Ollama o vLLM.
- Latencia y throughput: no disponibles. El autor indica ejecucion en CPU con Trasformers 5.22.2 y PyTorch 2.15.0, sin cifras de velocidad.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Rendimiento en la tarea | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| DeepSeek Coder 1.3B Instruct (base, stock) | 1,3B | no disponible | 2/16 proyectos (full), 41/48 HumanEvalPack | DeepSeek License Agreement | Hugging Face, ampliamente descargado |
| WSP Coding v28 (este modelo) | 1,3B | no disponible | 5/16 proyectos (full), 42/48 HumanEvalPack | DeepSeek License Agreement | Hugging Face, 0 descargas, 0 likes |
| Modelos comparables de codigo en rango 1-2B | no disponible en la informacion proporcionada | no disponible | no disponible | no disponible | no disponible |

La unica comparativa rigurosa disponible es contra el propio DeepSeek Coder 1.3B Instruct en la revision `e063262dac8366fc1f28a4da0ff3c50ea66259ca`. No se proporcionan datos frente a CodeLlama 7B, StarCoder2 3B ni otros modelos de la misma categoria.

## Limitaciones y advertencias

- Es una edicion experimental con 0 descargas y 0 likes; no ha sido validada por la comunidad ni por el equipo de DeepSeek AI.
- La muestra es muy pequena: 8 disenos de dominio en dos lenguajes, con p-valor no significativo (0,375) y resultados dependientes del orden de opciones, mezcla de tareas y distribucion de lotes.
- El propio autor advierte de que los resultados no demuestran una mejora general de programacion ni de agentes. En tareas sin sugerencias (funciones completas) tanto base como edit obtuvieron 0/4, y en la reparacion de h11 0.16.0 ninguno de los dos paso.
- Riesgo de alucinacion presente, inherente a un modelo de 1,3B; la edicion no lo mitiga y puede incrementar la deriva de tokens en prefijos no relacionados (1 cambio de control en la evaluacion del autor).
- Licencia restrictiva: DeepSeek License Agreement con las restricciones del Anexo A; se aplica al derivado y a su redistribucion. Antes de uso comercial conviene revisar el texto de la licencia.
- La procedencia es de un finetuning comunitario (el base es instruct) con una edicion manual de pesos; no hay pipeline reproducible de generacion del cambio mas alla del codigo y los datos publicados en `wsp`.
- Idiomas distintos de Python y Java no estan evaluados, y los metadatos no declaran idiomas del modelo base.
- El checkpoint pesa 2,7 GB para 1,3B parametros, lo que sugiere almacenamiento en BF16 mas ficheros auxiliares; no hay cuantizaciones oficiales publicadas.
- No se documentan soporte de tool calling, agentes ni modo thinking, por lo que no debe asumirse en produccion sin pruebas propias.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/zzzmahesh/deepseek-coder-1.3b-instruct-WSP-Coding-v28
- Modelo base: https://huggingface.co/deepseek-ai/deepseek-coder-1.3b-instruct
- Revision exacta del base usada en las pruebas: https://huggingface.co/deepseek-ai/deepseek-coder-1.3b-instruct/tree/e063262dac8366fc1f28a4da0ff3c50ea66259ca
- Dataset HumanEvalPack (mencionado en la evaluacion): https://huggingface.co/datasets/bigcode/humanevalpack
- Metadatos y comparaciones del estudio: `wsp.json` dentro del repositorio
- Trazas y casos por brazo: carpeta `wsp` del repositorio
- Licencia del derivado: fichero `LICENSE` del repositorio (DeepSeek License Agreement)
