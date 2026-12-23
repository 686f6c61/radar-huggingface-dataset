# thomashallock/abacus-row-reader

## Resumen

`abacus-row-reader` es una red neuronal convolucional de 2,8 millones de parámetros (11,3 MB en formato TF.js) desarrollada por el usuario thomashallock para leer de una sola vez todas las columnas de un ábaco (sorobán) a partir de una imagen en escala de grises de la fila completa. Para cada columna predice si la cuenta superior (heaven bead) está activada y cuántas cuentas inferiores (0 a 4) lo están, lo que permite reconstruir el número representado sin procesar columna a columna.

Es la última etapa del lector de cámara del proyecto abaci.one, que se ejecuta íntegramente en el navegador mediante TensorFlow.js, y sustituye desde el 23 de diciembre de 2026 a `abacus-column-reader`, que leía una columna cada vez. Su relevancia radica en que demuestra un pipeline de visión por computador totalmente «on-device», entrenado exclusivamente con datos sintéticos renderizados con Blender, sin ninguna fotografía real en el conjunto de entrenamiento.

La arquitectura es una CNN pequeña de cinco bloques convolucionales con salidas separadas para la cuenta superior (probabilidad binaria) y las inferiores (softmax sobre 0-4), con una heurística de confianza por columna que permite descartar lecturas dudosas.

## Especificaciones tecnicas

| Parametro | Valor |
|---|---|
| Arquitectura | CNN convolucional (5 bloques Conv 3x3 + BatchNorm + ReLU + MaxPool), entrenada en PyTorch y exportada a Keras 3 y TF.js |
| Parametros totales | 2.821.014 |
| Parametros activos | no disponible (no es MoE) |
| Longitud de contexto | no aplica (modelo de clasificación de imagen); entrada `(N, 256, 48·(n+2), 1)` para ábacos de n columnas |
| Tipos de cuantizacion | no disponible; pesos en float32 |
| Idiomas soportados | no aplica (modelo de visión) |
| Licencia | Apache 2.0 |
| Formato de pesos | TF.js GraphModel (`model.json` + `group1-shard1of1.bin`) y Keras 3 (`row-reader-all.keras`) |

## Arquitectura y entrenamiento

El modelo tiene 2.821.014 pesos, todos entrenados desde cero (sin pesos preentrenados). El cuerpo consta de cinco bloques de convolución 3x3 con 24, 48, 96, 128 y 128 canales respectivamente, cada uno seguido de BatchNorm, ReLU y MaxPool (2x1 en el primer bloque, según la model card). La entrada es una imagen en gris normalizada a [0, 1] de 256 filas por 48 píxeles por columna más un margen de una columna a cada extremo, lo que permite procesar ábacos de cualquier número de columnas.

La salida se divide en dos cabezas: una predice la probabilidad de que la cuenta superior esté activada (`(N, 1, n, 1)`) y la otra aplica softmax sobre 0 a 4 cuentas inferiores activadas (`(N, 1, n, 5)`). El dígito se calcula como `5·[heaven > 0.5] + argmax(earth)` y la confianza como `sqrt(abs(heaven − 0.5)·2·max(earth))`.

El entrenamiento se realizó exclusivamente con imágenes sintéticas renderizadas en Blender, incluyendo tanto el ábaco impreso en 3D de Abacus Studio como un sorobán 1/4 estándar. No se empleó ninguna fotografía real como ejemplo de entrenamiento. El recorte del sorobán se define en `soroban-cut.json` con un rango de profundidad de `[-0.12, 1.17]`. No se menciona en la información disponible el uso de RLHF, DPO ni técnicas de ajuste por preferencias, algo esperable en un modelo de clasificación de imagen.

## Capacidades

- Clasificación de imagen: lectura de la fila completa de un ábaco en una sola pasada, para cualquier número de columnas.
- Predicción por columna de la cuenta superior (binaria) y de las cuentas inferiores (0 a 4).
- Cálculo de una puntuación de confianza por columna que permite al sistema descartar lecturas dudosas.
- Compatibilidad con dos tipos de ábaco: el ábaco impreso en 3D de Abacus Studio y un sorobán 1/4 convencional.
- Ejecución en navegador mediante TensorFlow.js, sin servidor ni GPU dedicada.
- Integración con un pipeline de visión completo (localizador de marco, contador de columnas y lector de fila) en la aplicación abaci.one.
- No soporta tool calling, agentes ni capacidades multilingües, al no ser un modelo de lenguaje.

## Casos de uso

- Lectura de ábacos en aplicaciones educativas: el modelo puede integrarse en una web o app de aprendizaje del sorobán para comprobar en tiempo real el número representado por el alumno a partir de una foto tomada con la cámara del dispositivo, gracias a su ejecución en navegador con TF.js.
- Digitalización de cálculos en papel o pizarra: un profesor o estudiante puede fotografiar un ábaco físico y obtener el número representado sin introducirlo manualmente, usando el pipeline completo de abaci.one.
- Herramientas de accesibilidad: convertir la disposición física de un ábaco en texto o voz para personas con discapacidad visual, aprovechando la confianza por columna para avisar cuando la lectura no es fiable.
- Verificación de ejercicios en plataformas de enseñanza de aritmética: el modelo permite corregir automáticamente la representación de un número en un ábaco, con la ventaja de procesar la fila completa en una sola inferencia.
- Aplicaciones de visión «on-device» sin conexión: al pesar 11,3 MB y ejecutarse en TF.js, puede desplegarse en navegadores móviles o entornos sin acceso a servidores, útil en aulas con conectividad limitada.
- Investigación en visión sintética: el modelo sirve como caso de estudio de un pipeline entrenado solo con renderizados 3D y evaluado en dibujos retenidos, útil para estudiar la brecha entre datos sintéticos y fotografías reales.
- Integración en el laboratorio de abaci.one: el modelo está disponible en el laboratorio público del proyecto para probar lecturas sobre dibujos o con cámara propia, lo que facilita la validación por parte de terceros.

## Benchmarks y rendimiento

Los resultados declarados por el autor en el model-index (no verificados) corresponden a 800 dibujos retenidos, evaluados una sola vez con la cadena completa (incluyendo el localizador de marco `joint-dP2` y el contador de columnas `joint-c2dSF`):

| Metrica | Valor |
|---|---|
| Número completo correcto (cadena completa) | 75,4 % |
| Número completo incorrecto estando seguro (menor es mejor) | 14,1 % |
| Columnas individuales correctas (cadena completa) | 95,3 % |
| Columnas individuales incorrectas estando seguro (menor es mejor) | 3,5 % |

No se han publicado resultados de benchmarks adicionales en la información disponible.

## Requisitos de hardware

- VRAM estimada para inferencia: muy baja; el modelo pesa 11,3 MB en float32 y cabe holgadamente en cualquier dispositivo, incluidos móviles.
- GPU recomendadas: no requiere GPU dedicada; funciona en CPU y en GPU integrada mediante TF.js.
- Compatibilidad con GPU de consumo: sí, en cualquier GPU de consumo e incluso sin GPU.
- Opciones de despliegue: TensorFlow.js en navegador (GraphModel), Keras 3 para inferencia en Python; no se mencionan vLLM, llama.cpp, Ollama ni TGI, al no ser un modelo de lenguaje.
- Latencia y throughput estimados: no disponibles en la información proporcionada.

## Comparativa con modelos similares

| Modelo | Parametros | Contexto / entrada | Rendimiento | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| abacus-row-reader | 2,82 M | Fila completa de n columnas, 256x48·(n+2) px | 75,4 % número completo; 95,3 % columnas (dibujos retenidos) | Apache 2.0 | Hugging Face, TF.js y Keras |
| abacus-column-reader | no disponible | Una columna cada vez | no disponible | no disponible | Hugging Face (mismo autor) |
| abacus-column-counter | no disponible | Detección de columnas | no disponible | no disponible | Hugging Face (mismo autor) |
| abacus-frame-finder | no disponible | Localización del marco | no disponible | no disponible | Hugging Face (mismo autor) |

Los tres modelos comparables son etapas previas del mismo pipeline del autor; no se dispone de datos de parámetros ni de rendimiento de ellos en la información proporcionada. No se conocen alternativas externas comparables en la información disponible.

## Limitaciones y advertencias

- Entrenado solo con dibujos renderizados: ninguna fotografía real fue ejemplo de entrenamiento, y según la model card el modelo no supera la comprobación del propio autor sobre fotos reales.
- No rechaza columnas tapadas: a diferencia de `abacus-column-reader`, no se niega a leer una columna cubierta, por lo que no debe usarse en escenarios donde haya manos u objetos delante del ábaco.
- Riesgo de alucinación: un 14,1 % de números completos incorrectos «estando seguro» en dibujos retenidos indica que la confianza del modelo no es infalible; conviene combinar con la regla de aceptación de la app (confianza ≥ 0,5 por columna y tres lecturas coincidentes).
- Dependencia del pipeline: el rendimiento reportado (75,4 % en número completo) corresponde a la cadena completa con el localizador y el contador; errores en etapas previas degradan el resultado.
- Restricción de dominio: solo se ha validado con el ábaco de Abacus Studio y un sorobán 1/4; otros diseños de ábaco o condiciones de iluminación no están cubiertos.
- Licencia Apache 2.0: permite uso comercial con atribución y sin garantías; no se indican restricciones adicionales.
- Los resultados de benchmarks están marcados como no verificados por el autor.

## Enlaces

- Hugging Face: https://huggingface.co/thomashallock/abacus-row-reader
- Modelo previo (lector de columna): https://huggingface.co/thomashallock/abacus-column-reader
- Localizador de marco: https://huggingface.co/thomashallock/abacus-frame-finder
- Contador de columnas: https://huggingface.co/thomashallock/abacus-column-counter
- Aplicación abaci.one: https://abaci.one
- Generador de ábaco Abacus Studio: https://abaci.one/create/abacus
- Código del pipeline de visión: https://github.com/antialias/abaci-one/tree/main/apps/web/src/lib/vision
- Laboratorio de lectura de ábaco: https://madscience.haunt.house/labs/abacus-reader
