# stein-robotics/prefix-assembly-languages

## Resumen

`stein-robotics/prefix-assembly-languages` es un conjunto de dos vocabularios de prefix-tuning publicados por Stein Robotics como material complementario del trabajo *Prefix Assembly Languages* de Mike Fink. No se trata de un modelo entrenado de forma convencional: los ficheros liberados contienen exclusivamente parametros de prefijo (claves y valores por capa de atencion) que se inyectan sobre el modelo base `HuggingFaceTB/SmolLM2-135M-Instruct`, sin modificar ninguno de sus pesos.

Los dos vocabularios implementan estructuras de programa distintas: `machine` describe una maquina de registros con acarreo y memoria indexada (32 instrucciones), y `controller` describe un controlador de reglas de retroalimentacion discreta (25 reglas). En ambos casos un ensamblador externo convierte el programa en claves y valores que se suman a una base compartida, de modo que el modelo base ejecuta la logica del programa a traves de sus prefijos.

Su relevancia es de investigacion: demuestra que es posible representar y ejecutar programas estructurados sobre un modelo de 135 millones de parametros mediante prefijos aprendidos, con resultados verificados en aritmetica de diez digitos y en simulacion de controladores. No es un modelo listo para produccion ni se carga con un pipeline estandar de generacion de texto.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Prefix-tuning sobre transformer decoder (SmolLM2-135M-Instruct); 30 capas, 192 coordenadas por canal y capa |
| Parametros totales | No disponible (los ficheros contienen solo parametros de prefijo, no pesos del modelo) |
| Parametros activos | No aplica (no es MoE) |
| Longitud de contexto | No disponible |
| Tipos de cuantizacion | No disponible |
| Idiomas soportados | Ingles (`en`) |
| Licencia | No disponible |
| Formato de pesos | `safetensors` (prefijos) + JSON con orden de vocabulario y etapa de entrenamiento |

## Arquitectura y entrenamiento

El modelo base es SmolLM2-135M-Instruct, un transformer decoder de 135 millones de parametros con 30 capas. Sobre el se aprenden tensores de prefijo organizados en cuatro bloques: `B` (base compartida, forma 1 x 2 x 30 x 192), `C` (posiciones de ejecucion compartidas, 2 x 30 x 8 x 192), `E` (filas de primitivas con nombre, 15 o 66 x 2 x 30 x 192) y `A` (direcciones de maquina, 32 x 2 x 30 x 192). Los tensores almacenan desplazamientos en unidades de las escalas iniciales de clave y valor; los dos canales son key y value.

El entrenamiento es de tipo prefix-tuning: no se ajusta ningun peso de SmolLM2, sino que se optimizan los prefijos. El vocabulario `machine` se entreno en etapas: 1.600 actualizaciones de maquina de registros, 1.200 de memoria y una etapa final con 700 pasos. El vocabulario `controller` recibio 1.000 actualizaciones. Cada actualizacion utilizo 24 paginas generadas. Los prefijos son especificos del checkpoint del modelo base (revision `12fd25f77366fa6b3b4b768ec3050bf629380bac`), del tokenizador, del texto de inicializacion y del formato de ejecucion.

## Capacidades

- Ejecucion de programas de maquina de registros con acarreo y memoria indexada mediante el vocabulario `machine`.
- Evaluacion de reglas de retroalimentacion discreta (dos condiciones de entrada y una fuerza) mediante el vocabulario `controller`.
- Compilacion de programas a claves y valores por capa de atencion mediante un ensamblador personalizado.
- Aritmetica de diez digitos en el dominio de la maquina de registros (29 de 30 ensayos correctos).
- Simulacion de controladores sobre 29.622 acciones, incluyendo programas deliberadamente desestabilizadores.
- No soporta tool calling, agentes, vision, audio ni modo de razonamiento extendido.
- Capacidad multilingue limitada al ingles.

## Casos de uso

- Investigacion en representacion de programas: usar los prefijos como banco de pruebas para estudiar como un transformer de 135M puede ejecutar logica simbolica sin reentrenar pesos.
- Experimentos de ejecucion de codigo simbolico: el vocabulario `machine` permite compilar programas de registros a prefijos y medir la fidelidad de ejecucion frente a un interprete de referencia.
- Simulacion de controladores discretos: el vocabulario `controller` sirve para validar reglas de retroalimentacion en entornos simulados antes de portarlas a hardware o a un controlador real.
- Docencia y formacion: ilustra de forma reproducible la diferencia entre fine-tuning de pesos y prefix-tuning, con un modelo pequeno que cabe en CPU.
- Estudio de escalado de prefijos: comparar el coste de representar una maquina de 32 instrucciones frente a un controlador de 25 reglas sobre la misma arquitectura base.
- Reproduccion de resultados academicos: el repositorio de GitHub incluye instrucciones para cachear SmolLM2 y ejecutar los ejemplos en CPU, lo que facilita replicar las cifras del articulo.

## Benchmarks y rendimiento

| Prueba | Resultado | Contexto |
|---|---|---|
| Suma de diez digitos (prefijo `machine`) | 29 de 30 ensayos correctos | El arnes arrastra el estado generado cada ocho ciclos y usa presupuestos de longitud derivados de la referencia |
| Simulacion de controlador (`controller`) | Coincidencia con la referencia en 29.622 acciones | Incluye programas deliberadamente desestabilizadores |
| Interprete de texto de 40 posiciones | 310 trazas de suma correctas en una ejecucion | Experimento separado, no incluido en estos checkpoints |

No se han publicado resultados de benchmarks estandar (MMLU, HumanEval, GSM8K) en la informacion disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: no disponible de forma explicita; al tratarse de prefijos sobre un modelo de 135M de parametros, la huella es reducida y los ejemplos del autor se ejecutan con `--cpu`.
- GPU recomendadas: no disponible; el modelo base de 135M cabe en cualquier GPU consumer y tambien en CPU.
- Cabe en GPU consumer: si, al ser el modelo base de 135M de parametros.
- Opciones de despliegue: no se puede usar un pipeline estandar de generacion de texto; requiere el ensamblador y el arnes del repositorio de GitHub. No hay soporte documentado para vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput estimados: no disponible.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto | Enfoque | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| stein-robotics/prefix-assembly-languages | Prefijos sobre SmolLM2-135M | No disponible | Prefix-tuning para ejecucion de programas | No disponible | Hugging Face + GitHub |
| HuggingFaceTB/SmolLM2-135M-Instruct | 135M | No disponible | Modelo base instruct | No disponible | Hugging Face |
| Prefijos de texto de 40 posiciones (mismo articulo) | Prefijos sobre SmolLM2-135M | 40 posiciones | Interprete de listados de texto | No disponible | No liberado en este repo |

No se dispone de comparativas con otros modelos de la misma categoria en la informacion proporcionada.

## Limitaciones y advertencias

- Los ficheros contienen solo parametros de prefijo; cargar el modelo base con un pipeline estandar de generacion de texto no aplica estos prefijos.
- Los prefijos son especificos del checkpoint, tokenizador, texto de inicializacion y formato de ejecucion; cambiar cualquiera de ellos invalida el resultado.
- `machine` y `controller` se usan por separado y no son intercambiables.
- Combinaciones de primitivas no vistas y trazas mas largas pueden fallar.
- Las instrucciones de categoria de palabra, los scripts dependientes de estado y los experimentos de vision del articulo usan vocabularios separados no incluidos aqui.
- Ninguno de los prefijos liberados se ha evaluado como controlador de razonamiento abstracto.
- Los controladores se evaluaron unicamente en simulacion.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idioma limitado al ingles.
- Uso previsto: investigacion sobre representacion y ejecucion de programas.

## Enlaces

- Hugging Face: https://huggingface.co/stein-robotics/prefix-assembly-languages
- Modelo base: https://huggingface.co/HuggingFaceTB/SmolLM2-135M-Instruct
- Repositorio GitHub: https://github.com/Stein-Robotics/prefix-assembly-languages
- Instrucciones de ejecucion: https://github.com/Stein-Robotics/prefix-assembly-languages#run-the-examples
