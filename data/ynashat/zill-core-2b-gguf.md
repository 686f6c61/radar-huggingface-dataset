# ynashat/Zill-Core-2B-GGUF

## Resumen

Zill Core 2B es un modelo de generacion de texto de 1.942.653.248 parametros (aproximadamente 2B) especializado en arabe egipcio, desarrollado por un desarrollador independiente bajo el alias ynashat. Se trata de un fine-tune de huihui-ai/Huihui-Qwen3.5-2B-abliterated, que a su vez deriva de Qwen3.5-2B de Alibaba (licencia Apache-2.0); no esta entrenado desde cero. El modelo esta disenado para ejecutarse en dispositivos moviles sin conexion a internet, con una ventana de contexto configurable de 4096 tokens y cuantizacion Q4_K_M en formato GGUF.

Su relevancia radica en dos factores: por un lado, cubre un nicho poco atendido como es el arabe dialectal egipcio con razonamiento interno en ese mismo idioma (el modelo "piensa" en arabe sin traducir en tiempo de ejecucion); por otro, su tamano reducido permite despliegue local en hardware modesto. La model card lo etiqueta explicitamente como version beta y advierte de que el modelo base tiene rechazos reducidos (abliterated), lo que traslada la responsabilidad de uso al desarrollador de la aplicacion.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer (derivada de Qwen3.5-2B; detalles especificos no disponibles) |
| Parametros totales | 1.942.653.248 (~2B) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | 4096 tokens (valor indicado en el ejemplo de uso con llama-server) |
| Tipos de cuantizacion | Q4_K_M (formato GGUF) |
| Idiomas soportados | Arabe (incluido dialecto egipcio) e ingles |
| Licencia | Apache-2.0 |
| Formato de pesos | GGUF |

## Arquitectura y entrenamiento

El modelo hereda la arquitectura transformer de Qwen3.5-2B a traves del checkpoint intermedio Huihui-Qwen3.5-2B-abliterated, una variante con rechazos reducidos. No se dispone de informacion sobre el numero de tokens de entrenamiento, la composicion del dataset ni si se aplicaron tecnicas de RLHF o DPO en el fine-tune.

La innovacion destacable esta en el proceso de entrenamiento del razonamiento: los ejemplos de "thinking" provienen de un modelo profesor abierto de mayor tamano (Gemma 4, Apache-2.0) que razonaba antes de responder. Ese razonamiento se tradujo al arabe egipcio una unica vez, de forma offline, durante la preparacion de los datos. En inferencia, el modelo genera el razonamiento directamente en arabe sin realizar traduccion alguna. Segun la propia model card, el 98.8% del razonamiento en tareas de matematicas en arabe se escribe en arabe. El modelo emplea etiquetas think para delimitar el bloque de razonamiento.

## Capacidades

- Generacion de texto conversacional en arabe egipcio e ingles.
- Razonamiento interno en arabe (etiquetas think) antes de responder, sin traduccion en tiempo de ejecucion.
- Matematicas en arabe egipcio y en ingles (puntuaciones propias de 56.4 y 70.0 respectivamente).
- Tool calling / function calling: seleccion correcta de herramienta en el 96.5% de los casos y argumentos correctos en el 93.2%, segun pruebas propias del autor.
- Conocimiento general evaluado en arabe egipcio (Egyptian MMLU de 44.4 en pruebas propias).
- Capacidad multilingue limitada a arabe e ingles.
- No se ha probado la entrada de imagenes (vision no verificada).

## Casos de uso

- Asistente conversacional offline en movil: el modelo esta pensado para ejecutarse en dispositivo sin conexion, con cuantizacion Q4_K_M y contexto de 4096 tokens, lo que permite conversaciones multi-turno en arabe egipcio sin depender de la nube.
- Atencion al cliente en dialecto egipcio: su entrenamiento especifico en arabe egipcio lo hace adecuado para interacciones coloquiales con usuarios de Egipto, aunque en produccion publica habria que anadir salvaguardas propias por la reduccion de rechazos del modelo base.
- Agentes con tool calling: con un 96.5% de seleccion correcta de herramienta y 93.2% de argumentos correctos en pruebas propias, puede integrarse en flujos de agentes que invoquen APIs o funciones, siempre con validacion adicional en produccion.
- Tutoria de matematicas basicas en arabe: las puntuaciones propias (56.4 en matematicas en arabe egipcio, 70.0 en ingles) lo situan como asistente de apoyo para ejercicios escolares, con verificacion humana de resultados.
- Prototipado rapido de aplicaciones locales: su tamano (~2B) y formato GGUF permiten desplegarlo con llama.cpp o llama-server en portatiles y equipos de gama media para experimentar con razonamiento en arabe.
- Investigacion sobre razonamiento en dialectos arabes: el enfoque de destilar cadenas de pensamiento traducidas offline a arabe egipcio lo convierte en un caso de estudio reproducible para investigadores interesados en modelos pequenos multilingues.

## Benchmarks y rendimiento

Resultados de pruebas propias del autor, antes de la cuantizacion:

| Prueba | Zill Core 2B |
|---|---|
| Egyptian MMLU | 44.4 |
| Matematicas en arabe egipcio | 56.4 |
| Matematicas en ingles | 70.0 |
| Razonamiento escrito en arabe (matematicas en arabe) | 98.8% |
| Herramienta correcta seleccionada | 96.5 |
| Argumentos de herramienta correctos | 93.2 |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible, ni comparativas con modelos similares. Las cifras anteriores son pruebas internas del autor y no han sido verificadas de forma independiente.

## Requisitos de hardware

- VRAM estimada para inferencia: el repositorio ocupa 1.3 GB en Q4_K_M; con overhead de contexto (4096 tokens) se puede estimar un consumo de 2 a 3 GB de memoria, aunque no se proporcionan cifras oficiales.
- GPU recomendadas: no disponible. Por tamano, el modelo es apto para GPU consumer de gama media y baja (por ejemplo, RTX 3060 o superiores), aunque el autor no publica requisitos especificos.
- Cabe en GPU consumer: si, dado su tamano de ~2B en cuantizacion Q4_K_M; tambien es viable en CPU y en dispositivos moviles, que es el objetivo declarado del autor.
- Opciones de despliegue: llama.cpp / llama-server (el autor indica el comando `llama-server -m Zill-Core-2B-v2-Q4_K_M.gguf --jinja -c 4096`), y en general cualquier runtime compatible con GGUF (Ollama, entre otros). No se mencionan vLLM ni TGI.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

No se dispone de datos comparativos publicados en la informacion proporcionada. Como referencia estructural, el modelo deriva de Qwen3.5-2B (Alibaba, Apache-2.0) via Huihui-Qwen3.5-2B-abliterated, pero no se han publicado metricas comparativas entre ellos en la informacion disponible.

## Limitaciones y advertencias

- Version beta y de tamano reducido: el autor advierte de que puede inventar hechos y cometer errores de razonamiento; recomienda verificar nombres, fechas, libros y respuestas sobre medicina, derecho o dinero.
- Alucinacion: en una comprobacion manual pequena el modelo admitio no conocer un cientifico y una novela inventados, pero el autor aclara que fueron unos pocos prompts, no un benchmark.
- Poesia y relatos: rendimiento debil por escasez de ejemplos de entrenamiento; no sabe nombrar metros poeticos arabes.
- Rechazos reducidos: el modelo base es una variante abliterated, por lo que las aplicaciones publicas deben anadir sus propias salvaguardas; la responsabilidad de uso recae en el desarrollador.
- Vision: la entrada de imagenes no ha sido probada.
- Alcance linguistico: solo arabe (con foco en egipcio) e ingles; no hay soporte declarado para otros idiomas.
- Licencia Apache-2.0: permite uso comercial, pero al derivar de un modelo abliterated conviene revisar las implicaciones eticas y legales del uso en produccion.

## Enlaces

- Modelo en Hugging Face: https://huggingface.co/ynashat/Zill-Core-2B-GGUF
- Modelo base intermedio: https://huggingface.co/huihui-ai/Huihui-Qwen3.5-2B-abliterated
