# rajdeepp11/stethos

## Resumen

Stethos es una estación de trabajo local de aprendizaje automático multimodal para diagnóstico respiratorio, distribuida por el desarrollador independiente Rajdeep Sai Putta bajo licencia MIT. No es un modelo de lenguaje ni un transformer generativo: es una aplicación de escritorio construida con Tauri (Rust + React/TypeScript) que empaqueta un sidecar de Python con FastAPI y varios modelos de visión y audio especializados en tres modalidades clínicas: sonidos respiratorios, radiografía de tórax y espirometría. El repositorio de Hugging Face ocupa 23,8 GB e incluye instaladores de escritorio para Linux.

El sistema resuelve un problema concreto de despliegue: llevar inferencia multimodal respiratoria a un portátil o estación clínica sin depender de la nube. Para ello combina un clasificador CNN de sonidos respiratorios (normal, crepitantes, sibilancias o ambos), un DenseNet121 para 14 patologías en radiografía de tórax, un U-Net con backbone MobileNetV3 para segmentación de pulmones, corazón y tráquea, y un clasificador de patrones espirométricos (normal, obstructivo, restrictivo o mixto). Una capa de fusión agrega las tres señales.

La relevancia actual es la tendencia hacia herramientas clínicas de inferencia local y privacidad por diseño, con visor 3D de pulmones integrado (MPR cuádruple, renderizado volumétrico y mallas anatómicas). El proyecto está en fase temprana (versión 0.1.0, cero descargas y cero likes en Hugging Face) y no publica métricas de validación clínica.

## Especificaciones técnicas

| Parametro | Valor |
|---|---|
| Arquitectura | Aplicación de escritorio Tauri (Rust + React/TypeScript + three.js) con sidecar Python/FastAPI; modelos internos: CNN para audio, DenseNet121 y U-Net con MobileNetV3 para imagen, clasificador tabular para espirometría |
| Parametros totales | no disponible |
| Parametros activos | no aplica (no es MoE) |
| Longitud de contexto | no aplica (no es un modelo de lenguaje) |
| Tipos de cuantizacion | no disponible (el autor distribuye sidecar CPU y sidecar CUDA de 3,0 GB sin detallar cuantización) |
| Idiomas soportados | en (interfaz y documentación en inglés) |
| Licencia | MIT |
| Formato de pesos | no disponible (pesos empaquetados dentro del sidecar Python; instaladores .deb, .rpm, .AppImage y .pkg.tar.zst) |

## Arquitectura y entrenamiento

Stethos no es un modelo único sino un orquestador de cuatro componentes de inferencia. El módulo de sonidos respiratorios es un clasificador CNN que distingue cuatro clases (normal, crackle, wheeze, ambos). El módulo de radiografía combina un DenseNet121 de clasificación con 14 patologías y un U-Net con encoder MobileNetV3 para segmentación de pulmones, corazón y tráquea, devolviendo máscaras que alimentan el visor 3D. El módulo de espirometría clasifica el patrón funcional en normal, obstructivo, restrictivo o mixto. La capa de fusión combina las tres salidas en una evaluación conjunta.

La aplicación se organiza en un frontend React con three.js para el visor 3D (MPR axial/sagital/coronal/volumen, renderizado aditivo de 72 cortes, presets de ventana/nivel para pulmón, mediastino, hueso y tejido blando, mallas pulmonares generadas por transformada de distancia y heightfield, mediciones de distancia, ángulo y ROI, y mapas de color radiográfico, hueso, térmico, hot-iron, mamografía e invertido). El backend Rust gestiona el ciclo de vida del sidecar Python, que expone endpoints `/health`, `/inference`, `/fusion` y `/device`. No se documentan en la información disponible el número de tokens, la composición del dataset de entrenamiento, ni si hubo ajuste fino con datos clínicos reales; los datos de prueba son sintéticos y generados por scripts del propio repositorio.

## Capacidades

- Clasificación de sonidos respiratorios en cuatro categorías (normal, crepitantes, sibilancias, ambos) a partir de archivos WAV.
- Clasificación de radiografía de tórax en 14 patologías mediante DenseNet121.
- Segmentación anatómica de pulmones, corazón y tráquea mediante U-Net con MobileNetV3.
- Clasificación de patrones espirométricos en normal, obstructivo, restrictivo o mixto.
- Fusión multimodal de las tres señales en una salida conjunta.
- Visor 3D de pulmones con MPR cuádruple, renderizado volumétrico, mallas anatómicas por lóbulos y herramientas de medición.
- Inferencia local en CPU o GPU CUDA (sidecar CUDA de 3,0 GB distribuido aparte).
- Interfaz de escritorio empaquetada para Debian/Ubuntu/Mint, Fedora/RHEL/openSUSE, Arch/Manjaro y AppImage portable.
- No soporta tool calling, function calling, agentes ni razonamiento multi-paso: no es un modelo generativo.

## Casos de uso

- Triaje respiratorio en consulta sin conexión: el clínico introduce un WAV de auscultación y obtiene una clasificación preliminar de crepitantes o sibilancias, útil en entornos con conectividad limitada o requisitos de privacidad.
- Apoyo a la lectura de radiografía de tórax: el DenseNet121 genera una lista de 14 patologías candidatas y el U-Net superpone máscaras de pulmón, corazón y tráquea para revisión visual.
- Interpretación asistida de espirometría: el clasificador de patrones traduce una curva flujo-volumen en un patrón obstructivo, restrictivo o mixto como segunda opinión antes del informe.
- Formación y docencia: el visor 3D con MPR y mallas pulmonares permite explorar anatomía y segmentaciones en un portátil, sin PACS ni servidor.
- Investigación en fusión multimodal: la capa de fusión y los endpoints `/inference` y `/fusion` permiten experimentar con la combinación de audio, imagen y función pulmonar sobre datos sintéticos incluidos.
- Desarrollo de prototipos clínicos: al ser MIT y estar construido sobre Tauri y FastAPI, un equipo puede extender plugins (`cxr.py`, `breath.py`, `spirometry.py`, `fusion.py`) e integrarlos en su propio flujo.
- Despliegue en estaciones de trabajo aisladas: los instaladores de 470-960 MB y el sidecar CPU permiten instalar en equipos sin GPU y sin acceso a internet.

## Benchmarks y rendimiento

No se han publicado resultados de benchmarks en la información disponible. La model card no incluye métricas de sensibilidad, especificidad, AUC ni comparación con conjuntos de validación clínica para ninguno de los cuatro módulos.

## Requisitos de hardware

- VRAM estimada: no disponible para el sidecar CUDA (3,0 GB de paquete); el sidecar CPU no requiere GPU.
- GPU recomendadas: no especificadas por el autor; el sidecar CUDA asume CUDA 12 y el proyecto se compila con CUDA 12 opcional.
- Cabe en GPU de consumo: probablemente sí, dado el tamaño de los modelos (DenseNet121, MobileNetV3 U-Net y una CNN de audio), pero el autor no publica requisitos mínimos.
- Opciones de despliegue: aplicación de escritorio Tauri con sidecar Python/FastAPI; no se documenta soporte para vLLM, llama.cpp, Ollama ni TGI porque no es un modelo de lenguaje.
- Latencia y throughput: no disponibles.
- Almacenamiento: instaladores de 470 MB (Arch), 566 MB (AppImage) y 960 MB (.deb y .rpm); repositorio completo de 23,8 GB.

## Comparativa con modelos similares

| Modelo | Tipo | Modalidades | Contexto | Licencia | Disponibilidad |
|---|---|---|---|---|---|
| Stethos | Suite clínica de escritorio con modelos CNN/DenseNet/U-Net | Audio respiratorio, radiografía, espirometría, fusión | no aplica | MIT | Hugging Face + GitHub |
| Modelos de clasificación CXR tipo CheXNet (DenseNet121) | Modelo único de clasificación de radiografía | Radiografía | no aplica | variable | Repositorios académicos |
| Herramientas de auscultación con CNN (p. ej. clasificadores ICBHI) | Modelo único de audio | Audio respiratorio | no aplica | variable | Repositorios académicos y papers |

No se dispone de una comparativa cuantitativa publicada entre Stethos y alternativas, ni de métricas que permitan situarlo frente a clasificadores CXR o de auscultación de referencia. La comparación anterior es estructural, no de rendimiento.

## Limitaciones y advertencias

- No es un modelo de lenguaje: no genera texto, no razona, no soporta tool calling ni agentes; cualquier expectativa en ese sentido es incorrecta.
- No se publican métricas de validación clínica, sensibilidad, especificidad ni AUC; no debe usarse como dispositivo médico sin validación regulatoria independiente.
- Los datos de prueba incluidos son sintéticos y generados por scripts del propio autor, no cohortes clínicas reales.
- El proyecto está en versión 0.1.0, con cero descargas y cero likes en Hugging Face; madurez y mantenimiento no están demostrados.
- La documentación y la interfaz están solo en inglés.
- El sidecar CUDA (3,0 GB) no está empaquetado en los instaladores; requiere ejecución manual y binario de desarrollo.
- Riesgo de sesgo y de generalización limitada: al no documentarse la composición del dataset de entrenamiento, no puede evaluarse la representatividad poblacional ni el sesgo por subgrupos.
- Aunque la licencia es MIT, el uso clínico real exige cumplimiento normativo (MDR en la UE, FDA en EE. UU.) que el proyecto no aborda.
- La instalación mediante `curl | bash` desde un repositorio de GitHub implica un riesgo de cadena de suministro que conviene revisar antes de desplegar en entornos sanitarios.

## Enlaces

- Hugging Face: https://huggingface.co/rajdeepp11/stethos
- Archivos del repositorio en Hugging Face: https://huggingface.co/rajdeepp11/stethos/tree/main
- Repositorio GitHub: https://github.com/RajdeepSaiPutta/stethos
- Script de instalación: https://raw.githubusercontent.com/RajdeepSaiPutta/stethos/main/install.sh
- Dataset de prueba (mismo ID en Hugging Face): https://huggingface.co/datasets/rajdeepp11/stethos
