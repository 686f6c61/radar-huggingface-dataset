# ScAGI/hand-set-neural-arithmetic

## Resumen

Hand-set neural arithmetic es un conjunto de redes neuronales ReLU de pequeno tamano publicadas por el autor ScAGI en Hugging Face. Su particularidad es que todos los coeficientes y sesgos se asignan directamente por construccion: no se ha utilizado ningun optimizador, actualizacion de gradiente, checkpoint aprendido ni conjunto de datos de entrenamiento. Las entradas y salidas son bits de circuito, no tokens de lenguaje natural.

El modelo implementa operaciones aritmeticas de formato fijo sobre enteros sin signo de 8 y 16 bits: paridad, suma o multiplicacion seleccionada por una entrada, y division con cociente, resto y bandera de error. El autor lo presenta explicitamente como una demostracion de asignacion manual de pesos y no como evidencia de razonamiento de lenguaje ni de generalizacion fuera de las operaciones implementadas.

Es relevante como pieza didactica y de investigacion en el area de ML interpretable y edicion directa de pesos: permite inspeccionar y modificar aristas y sesgos concretos, comparar digests de salida antes y despues de una edicion, y verificar resultados de forma determinista con Node.js sin dependencias. No es un modelo de lenguaje ni un modelo generativo.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Redes ReLU de formato fijo con pesos asignados manualmente (no entrenadas) |
| Parametros totales | no disponible (los parametros se exportan en `weights.json`, sin cifra agregada publicada) |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (entradas y salidas son bits de circuito) |
| Tipos de cuantizacion | no disponible (los pesos son enteros definidos por construccion) |
| Idiomas soportados | no disponible (no procesa lenguaje natural) |
| Licencia | no disponible |
| Formato de pesos | JSON (`weights.json`), con verificacion en Node.js 20+ sin dependencias |

## Arquitectura y entrenamiento

La arquitectura consiste en redes de unidades ReLU donde cada fila de compuerta se define como `[bias, source0, weight0, source1, weight1, ...]`; las conexiones no listadas tienen peso cero. Un ID de nodo inferior a `m` es una entrada y los IDs posteriores son salidas ReLU en orden de compuerta. El wrapper de paridad almacena la puntuacion de decision afin con signo como la diferencia de dos ReLU. Las redes de paridad se publican con 1, 2, 4 y 8 unidades ocultas.

No existe entrenamiento: no hay optimizador, actualizaciones de gradiente, checkpoint aprendido ni dataset. La red de operador calcula ambas ramas (suma y multiplicacion) y selecciona una dentro de la red, lo que demuestra salida dependiente de la entrada pero no ahorra computo. La division devuelve cociente, resto y bandera de error; un divisor cero produce cociente y resto cero con la bandera de error activada. La verificacion se realiza con `verify.cjs`, que define entradas deterministas y calcula los resultados objetivo de forma independiente, y el sandbox de edicion acepta valores enteros antiguos y nuevos para una arista o sesgo existente, calcula digests de linea base y candidato, y reporta diferencias exactas de salida sin sobrescribir la linea base.

## Capacidades

- Aritmetica de formato fijo sobre enteros sin signo de 8 bits: paridad (salida EVEN u ODD), suma, multiplicacion y division.
- Division de 16 bits con cociente, resto y bandera de error, verificada sobre 16.384 casos deterministas aleatorios y de borde (no exhaustiva).
- Seleccion de operador dependiente de la entrada (suma o multiplicacion) mediante un token de entrada.
- Inspeccion de pesos y edicion directa de aristas y sesgos con reporte de diferencias exactas de salida.
- Verificacion determinista reproducible con Node.js 20+ sin dependencias.
- No soporta tool calling, agentes, razonamiento multi-paso, capacidades multilingues, vision ni audio.

## Casos de uso

- Docencia sobre interpretabilidad: inspeccionar `weights.json` para mostrar como una red ReLU puede implementar paridad o division sin entrenamiento, usando la herramienta de inspeccion incluida.
- Experimentos de edicion directa de pesos: modificar una arista o sesgo concreta en el sandbox y comparar los digests de linea base y candidato para medir el impacto exacto en la salida.
- Verificacion de circuitos aritmeticos: ejecutar `verify.cjs` para comprobar de forma determinista que las redes producen los resultados esperados sobre entradas generadas.
- Pruebas de regresion de herramientas de edicion de modelos: usar el sandbox como caso de prueba controlado donde se conoce la salida correcta para cada edicion.
- Demostracion de seleccion dependiente de la entrada: estudiar la red de operador que calcula ambas ramas y selecciona una, como ejemplo de computo condicional sin ahorro de computo.
- Material de referencia para investigacion en ML interpretable: comparar el comportamiento de redes con 1, 2, 4 y 8 unidades ocultas en la tarea de paridad de 8 bits.

## Benchmarks y rendimiento

| Red | Prueba | Salidas correctas |
|---|---|---|
| Paridad, 1 unidad oculta | Todas las entradas sin signo de 8 bits, salida EVEN u ODD | 129 / 256 |
| Paridad, 2 unidades ocultas | Todas las entradas sin signo de 8 bits, salida EVEN u ODD | 136 / 256 |
| Paridad, 4 unidades ocultas | Todas las entradas sin signo de 8 bits, salida EVEN u ODD | 192 / 256 |
| Paridad, 8 unidades ocultas | Todas las entradas sin signo de 8 bits, salida EVEN u ODD | 256 / 256 |
| Suma o multiplicacion seleccionada por una entrada | Todos los pares sin signo de 8 bits para cada operador | 131.072 / 131.072 |
| Division sin signo de 8 bits | Todos los pares de entrada, incluidos divisores cero | 65.536 / 65.536 |
| Division sin signo de 16 bits | 16.384 casos deterministas aleatorios y de borde | 16.384 / 16.384 |

## Requisitos de hardware

- Inferencia en CPU: las redes son de formato fijo y se ejecutan con Node.js 20+ sin dependencias; no requieren GPU.
- VRAM estimada: no aplica; los pesos se almacenan en JSON y el consumo de memoria es minimo.
- GPU recomendadas: no aplica.
- Cabe en cualquier equipo consumer capaz de ejecutar Node.js 20+.
- Opciones de despliegue: ejecucion directa con `node verify.cjs` y `node weight-edit-lab.cjs`; no se documentan integraciones con vLLM, llama.cpp, Ollama ni TGI.
- Latencia y throughput: no disponibles.

## Comparativa con modelos similares

No disponible. No se han identificado en la informacion proporcionada modelos comparables de la misma categoria (redes aritmeticas con pesos asignados manualmente y verificacion determinista).

## Limitaciones y advertencias

- No es un modelo de lenguaje: las entradas y salidas son bits de circuito, no tokens de lenguaje natural.
- No hay entrenamiento ni generalizacion: el autor advierte explicitamente que no constituye evidencia de razonamiento de lenguaje ni de generalizacion fuera de las operaciones implementadas.
- La red de paridad con menos unidades ocultas no acierta en todos los casos (129/256, 136/256 y 192/256 con 1, 2 y 4 unidades).
- La verificacion de division de 16 bits no es exhaustiva: cubre 16.384 casos deterministas, no todas las entradas posibles.
- La red de operador calcula ambas ramas y selecciona una, por lo que no ahorra computo.
- Licencia no disponible: no se puede confirmar el uso comercial.
- Idiomas no disponibles: el modelo no procesa lenguaje natural.
- El sandbox de edicion nunca sobrescribe la linea base ni guarda candidatos; un candidato peor se reporta como peor, no se oculta.

## Enlaces

- Hugging Face: https://huggingface.co/ScAGI/hand-set-neural-arithmetic
