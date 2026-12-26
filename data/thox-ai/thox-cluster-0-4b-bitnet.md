# Thox-ai/thox-cluster-0.4b-bitnet

## Resumen

ThoxCluster-0.4B es un modelo de lenguaje decoder-only de 387 millones de parametros con pesos ternarios ({-1, 0, +1}) en formato 1.58-bit, desarrollado por Thox-ai. Se construye sobre THOX-ARCH v1.0 (`thoxmicro-mesh`) y esta inicializado y destilado a partir del modelo base Thox-ai/ThoxEdge-0.5B. Su proposito es ejecutarse de forma distribuida en un ThoxCluster: un nodo maestro mas seis nodos de computo, con cuatro capas transformer cada uno, comunicados mediante un protocolo de activaciones agnostico al transporte.

La relevancia tecnica del checkpoint reside en que todas las proyecciones se ejecutan con un kernel GEMV de solo enteros, sin multiplicaciones en punto flotante en los nodos de computo, y en que los pesos se almacenan en un contenedor ternario empaquetado (`ttq`/`tq1`) con activaciones INT8 y embedding atado en INT4. En la porcion de evaluacion publicada sobre wikitext-103 obtuvo una perplejidad de 21,82 (CE 3,0830 nats) en los numeros desplegados, por debajo del profesor FP (PPL 22,9). Es un checkpoint v0.1 con entrenamiento limitado a 15 millones de tokens, por lo que su utilidad practica es hoy experimental.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Transformer decoder-only con pesos ternarios (THOX-ARCH v1.0, `thoxmicro-mesh`); particionada en 7 etapas (1 maestro + 6 nodos, 4 capas por nodo) |
| Parametros totales | 386.542.464 (387M, metadatos del Hub) |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no disponible (la evaluacion usa bloques de 512 tokens) |
| Tipos de cuantizacion | Ternaria 1.58-bit ({-1, 0, +1}) con escalas por grupo en fp16, activaciones INT8, cache KV INT8, embedding atado INT4, LM head INT8, QAT (quantization-aware training) |
| Idiomas soportados | no disponible |
| Licencia | Apache-2.0 |
| Formato de pesos | safetensors (libreria transformers); contenedor ternario empaquetado `ttq`/`tq1` para la ruta de firmware |

## Arquitectura y entrenamiento

El modelo sigue THOX-ARCH v1.0 (`thoxmicro-mesh`), un plan de tensores y forward pass pensado para reparto por capas entre nodos de un cluster: un nodo maestro y seis nodos de computo con cuatro capas transformer cada uno, que intercambian estados ocultos mediante el protocolo de activaciones `tap` + `shard`. Las proyecciones se ejecutan con kernel GEMV de enteros y los pesos se almacenan en el formato ternario `tq1`, con escalas por grupo en fp16. La cache KV y la cabeza LM se operan en INT8, y el embedding atado en INT4.

El entrenamiento parte de Thox-ai/ThoxEdge-0.5B como inicializacion y profesor de destilacion, y suma un corpus de planificacion propio (`thox-mesh-cognition`, generado con oraculo) orientado a razonamiento sobre un roster de nodos THOX. Se aplico QAT para recuperar el rendimiento tras la ternarizacion. El autor declara 15 millones de tokens de entrenamiento, un orden de magnitud por debajo de los 1-10B que se suelen reportar para recuperar un modelo de clase 0,5B en QAT ternario. La evaluacion desplegada reporta CE 3,0830 nats y PPL 21,82 frente a 12,22/202.045 de una ternarizacion posterior sin QAT, y CE 3,0836 en la ruta de firmware con seis instancias reales por el formato de trama. El autor documenta que los errores de cuantizacion combinados costaron 0,038 nats, mientras que tres bugs de metadatos de exportacion (bias de atencion, convencion RoPE y marco de escalas ternarias permutado) costaron hasta 10,3 y 1,56 nats y un 14,3% de digitos q/k invertidos, lo que llevo a un empaquetador que cruza las declaraciones del config con los pesos.

## Capacidades

- Generacion de texto autoregresiva en continuaciones cortas.
- Plantilla de chat disponible, con instrucciones basicas.
- Razonamiento guiado sobre un roster de nodos THOX (corpus de planificacion `thox-mesh-cognition`).
- Ejecucion distribuida por etapas en un cluster con protocolo de activaciones `tap`/`shard`.
- Inferencia con numeros enteros en nodos de computo (kernel GEMV entero, activaciones INT8).
- Soporte de tool calling / function calling: no disponible.
- Razonamiento multi-paso y agentes: no disponible como capacidad declarada.
- Capacidades multilingues: no disponible.
- Modo thinking, vision, audio: no disponible.

## Casos de uso

- Evaluacion de investigacion en cuantizacion ternaria: sirve como referencia reproducible para medir el coste de QAT, escalas por grupo, cache KV INT8 y LM head INT8 sobre un mismo slice de wikitext-103, con el metodo de cambiar una condicion cada vez.
- Prototipos de inferencia distribuida por capas: permite validar un plan de particion 1+6 nodos con cuatro capas por etapa y un protocolo de activaciones agnostico al transporte antes de portar cargas mayores.
- Pruebas de empaquetado y verificacion de contenedores: su historial de bugs de metadatos lo convierte en un banco de pruebas para empaquetadores que cruzan config y pesos (bias de atencion, convencion RoPE, marcos de escala).
- Validacion de kernels enteros GEMV: util para comprobar en simulador o firmware que un kernel entero reproduce los numeros declarados (CE 3,0836 en la ruta de firmware frente a 3,0830 en host).
- Destilacion y ajuste posterior: al estar bajo Apache-2.0 y disponible en safetensors con transformers, puede usarse como punto de partida para experimentos de recuperacion tras QAT con mas tokens.
- Demostracion tecnica de modelos 1.58-bit en el borde: su tamano (387M parametros, repo de 1,0 GB) permite experimentar con despliegue ternario en entornos con memoria muy limitada, siempre que no se exija precision factual.

## Benchmarks y rendimiento

Evaluacion sobre el mismo slice retenido (16 x 512 tokens de wikitext-103 validacion) con los numeros desplegados: pesos ternarios, activaciones INT8 y embedding atado INT4.

| Modelo / configuracion | CE (nats) | PPL |
|---|---:|---:|
| Cuantizacion ternaria posterior al entrenamiento (sin QAT) | 12,22 | 202.045 |
| ThoxCluster-0.4B (este checkpoint) | 3,0830 | 21,82 |
| Profesor FP (cota superior) | 3,13 | 22,9 |
| Baseline uniforme, ln(32000) | 10,37 | 32.000 |

Medicion de la ruta de firmware: CE 3,0836 (PPL 22) con seis instancias de etapa reales sobre el formato de trama real.

Coste de los cuantizadores desplegados (checkpoint de mitad de entrenamiento; leer deltas, no niveles):

| Configuracion en host | CE | Delta |
|---|---:|---:|
| Pesos ternarios + activaciones INT8, KV/head/scales en fp32 | 3,8379 | — |
| + cache KV INT8 (escalas por posicion) | 3,8712 | +0,0333 |
| + LM head fiel al dispositivo (entrada INT8, escala de fila fp16) | 3,8725 | +0,0013 |
| + escalas ternarias por grupo en fp16 (como las guarda TQ1) | 3,8763 | +0,0038 |

Coste de defectos de metadatos en la exportacion:

| Defecto | Coste |
|---|---:|
| Config con `attention_bias: false` junto a pesos con biases | 10,3 nats |
| Campo de convencion RoPE que describe otro artefacto | 1,56 nats |
| Marco de escalas ternarias no declarado, permutado dos veces | 14,3% de digitos q/k invertidos |
| Todos los cuantizadores desplegados combinados | 0,038 nats |

## Requisitos de hardware

- VRAM estimada para inferencia: el repo ocupa 1,0 GB en disco (safetensors); con pesos ternarios empaquetados y embedding INT4, la huella de pesos es del orden de cientos de MB, pero no se publica una cifra de VRAM medida.
- GPU recomendadas: no disponible; el autor no publica requisitos de GPU.
- Encaje en GPU de consumo: no confirmado por mediciones; por tamano (387M parametros en 1.58-bit) cabe previsiblemente en GPU de consumo de 8-16 GB, pero no hay validacion publicada.
- Opciones de despliegue: transformers (libreria declarada), safetensors, text-generation-inference y endpoints compatibles segun tags del Hub; ruta propia de firmware con contenedor `ttq`/`tq1` y protocolo `tap`/`shard` para el cluster de 7 nodos.
- Hardware fisico: no validado. Todas las cifras proceden del host o del simulador; el firmware compila y el simulador ejecuta los fuentes reales sobre el formato de trama real, pero el checkpoint no se ha ejecutado en hardware de cluster fisico.
- Latencia y throughput: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Formato / cuantizacion | Contexto | Rendimiento publicado | Licencia | Disponibilidad |
|---|---|---|---|---|---|---|
| ThoxCluster-0.4B | 387M | Ternario 1.58-bit (QAT), safetensors | no disponible (eval. a 512 tokens) | PPL 21,82 en wikitext-103 (numeros desplegados) | Apache-2.0 | Publico en Hugging Face |
| Thox-ai/ThoxEdge-0.5B (base y profesor) | ~0,5B | no disponible (profesor FP) | no disponible | PPL 22,9 como cota superior en la misma eval. | no disponible | Publico en Hugging Face |
| Alternativas ternarias 1.58-bit de la misma clase | no disponible | no disponible | no disponible | no disponible | no disponible | no disponible |

## Limitaciones y advertencias

- Entrenado con solo 15 millones de tokens, frente a los 1-10B habituales para recuperar un modelo de clase 0,5B con QAT ternario; el autor lo califica como v0.1 experimental.
- Claramente inferior al profesor FP; el recuerdo de hechos esta degradado.
- Muestras publicadas con errores factuales graves: "The capital of France is the capital of the United Kingdom…" y "Water boils at 1000 K".
- Bueno en continuaciones cortas, debil en cadenas de razonamiento largas; el seguimiento de instrucciones es superficial pese a funcionar la plantilla de chat.
- Riesgo de alucinacion elevado en consultas factuales; no usar en produccion sin validacion externa.
- Idiomas soportados no declarados; el comportamiento fuera del ingles no esta evaluado.
- Sin validacion en hardware de cluster fisico: las cifras provienen de host y simulador.
- Los resultados de cuantizacion no son generalizables: el autor advierte de que sus magnitudes son especificas de este modelo, escala y punto de entrenamiento.
- El autor senala que un cuarto experimento de empaquetado (busqueda de escala que minimiza el error de reconstruccion) empeoro el modelo en 0,41 nats al aumentar los pesos anulados (49,4% frente a 34,8%).
- Licencia Apache-2.0: permite uso comercial, pero al ser un checkpoint v0.1 sin evaluacion de seguridad ni de sesgos, conviene tratarlo como material de investigacion.
- Nota de visibilidad de la model card: el texto que describe el repositorio como privado o interno refleja su estado cuando se redacto la card; a 23 de diciembre de 2026 el repositorio es publico.

## Enlaces

- Hugging Face: https://huggingface.co/Thox-ai/thox-cluster-0.4b-bitnet
- Modelo base y profesor: https://huggingface.co/Thox-ai/ThoxEdge-0.5B
- Paper, blog, repositorio de codigo y demo: no disponibles en la informacion proporcionada.
